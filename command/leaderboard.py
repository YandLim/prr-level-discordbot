from discord.ext import commands
from utils.embeds import LeaderboardEmbed
from utils import database, levels

class LeaderBoards(commands.Cog):
    def __init__(self, bot):
        self.clean_data = []
        self.bot = bot
    
    @commands.command()
    async def leaderboard(self, ctx):
        guild_id = ctx.author.guild.id
        db_data = database.check_data("user1_id, user2_id, points, total_minutes", f"guild_id = {guild_id}")

        sorted_levels = sorted(db_data, key=lambda x: x["points"], reverse=True)

        for data in sorted_levels:
            points = data["points"]
            level = levels.get_level(user_points=points)

            self.clean_data.append({
                "user1": self.bot.get_user(data["user1_id"]).display_name,
                "user2": self.bot.get_user(data["user2_id"]).display_name,
                "points": points,
                "level": level["level_name"],
                "emote": level["level_emoji"],
                "minutes": data["total_minutes"]
            })

        embed = LeaderboardEmbed.leaderboard(self.clean_data)
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(LeaderBoards(bot))