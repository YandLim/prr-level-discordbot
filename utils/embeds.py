from utils import levels
import discord

class StatsEmbed:
    async def user_name(self, ctx, data, target_user) -> tuple:
        user_id = target_user
        if user_id == data["user1_id"]:
            user2_nickname = ctx.guild.get_member(data["user2_id"]).display_name
            if not user2_nickname:
                user2_nickname = await self.bot.fetch_user(data["user2_id"])

            user1_nickname = self.bot.get_user(user_id).display_name
        
        else:
            user1_nickname = ctx.guild.get_member(data["user1_id"]).display_name
            if not user1_nickname:
                user1_nickname = await self.bot.fetch_user(data["user1_id"])
                
            user2_nickname = self.bot.get_user(user_id).display_name
        return user1_nickname, user2_nickname


    async def build_embed(self, ctx, user_data: dict, page: int, total_pages: int, user_target):
        embed = discord.Embed(
            title=self.bot.get_user(user_target).display_name,
            description="PRR Stats — All Server",
            color=0xa78bfa
        )

        for pair in user_data:  # pairs = hasil fetchall(), 5 row per halaman
            level_data = levels.get_level(pair["points"])
            user1_nickname, user2_nickname = await self.user_name(ctx, pair, user_target)

            embed.add_field(
                name=f"{level_data['level_emoji']} {level_data['level_name']}",
                value=f"{user1_nickname} & {user2_nickname}\n⭐ {pair['points']:,} pts | 🕐 {pair['total_minutes']} Minutes\n",
                inline=False
            )

        embed.set_footer(text=f"Page {page} / {total_pages}")
        return embed


class VoiceTrackerEmbed:
    def build_level_up_embed(self, user1_name: int, user2_name: int, old_level: int, level_after: dict, total_points: int) -> discord.embeds:
        # Ambil data level baru
        new_color = level_after["level_color"]
        new_emoji = level_after["level_emoji"]
        new_name  = level_after["level_name"]

        level_before = levels.get_level(level=old_level)

        # Ambil data level lama
        old_emoji = level_before["level_emoji"]
        old_name  = level_before["level_name"]

        embed = discord.Embed(
            title=f"{new_emoji}  Level Up!",
            color=new_color
        )

        embed.add_field(
            name="👥  Pair",
            value=f"**{user1_name}  &  {user2_name}**",
            inline=False
        )

        embed.add_field(
            name="📈  Level",
            value=f"<:{old_emoji}> **{old_name}**  →  <:{new_emoji}> **{new_name}**",
            inline=False
        )

        embed.add_field(
            name="⭐  Total Points",
            value=f"**{total_points:,} pts**",
            inline=False
        )

        embed.set_footer(text="PRR Level Bot  •  Keep vibing together! 🎵")
        return embed
    
    
    def get_fallback_channel(self, guild: int) -> discord.TextChannel | None:
        # Cari channel pertama yang bisa ditulis bot
        for channel in guild.text_channels:
            if channel.permissions_for(guild.me).send_messages:
                return channel
        return None  # tidak ada channel yang bisa ditulis
    
class LevelEmbed:
    async def levels(self, level_list):
        embed = discord.Embed(
            title="🏆  PRR Level List",
            description="Points required to reach each level",
            color=0x5865f2
        )

        for level_id, data in level_list.items():
            embed.add_field(
                name=f"{data['emote']}  {data['name']}",
                value=f"**{data['threshold']:,} pts**",
                inline=False
            )

        embed.set_footer(text="PRR Level Bot  •  Keep vibing together! 🎵")
        return embed
    

class LeaderboardEmbed:
    @staticmethod
    def leaderboard(pairs: list[dict]) -> discord.Embed:
        """
        pairs: list of dict, sorted by points desc, max 10
        Each dict: {
            "user1": str,  # display name
            "user2": str,  # display name
            "points": float,
            "level": int,
            "level_name": str,
            "hours": float
        }
        """
         
        embed = discord.Embed(
            title="👥  PRR Pair Leaderboard",
            description="Top 10 pairs with the most time together",
            color=0x5865f2
        )

        RANK_MEDALS = {1: "🥇", 2: "🥈", 3: "🥉"}

        for rank, pair in enumerate(pairs[:10], start=1):
            medal    = RANK_MEDALS.get(rank, f"`#{rank}`")
            user1    = pair["user1"]
            user2    = pair["user2"]
            points   = pair["points"]
            lvl_name = pair["level"]
            lvl_emote = pair["emote"]
            minutes    = pair["minutes"]

            embed.add_field(
                name=f"{medal}  {user1}  ×  {user2}",
                value=(
                    f"⭐ **{points:,.1f} pts** — {lvl_emote}{lvl_name}\n"
                    f"🕐 {minutes:.1f} minutes together"
                ),
                inline=False
            )

        embed.set_footer(text="PRR Level Bot  •  Keep vibing together! 🎵")
        return embed