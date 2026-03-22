from discord.ext import commands
import discord

class Help(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def help(self, ctx):
        embed = discord.Embed(
            title="📖  PRR Bot — Command List",
            description="Prefix: **!**   |   Track your voice chat pairs & levels",
            color=0x5865f2
        )

        embed.add_field(
            name="!stats",
            value=(
                "View all your pairs across every server\n"
                "`!stats` `!stats @user`"
            ),
            inline=False
        )

        embed.add_field(
            name="!leaderboard",
            value=(
                "View top pairs in this server ranked by points\n"
                "`!leaderboard`"
            ),
            inline=False
        )

        embed.add_field(
            name="!levels",
            value=(
                "View all PRR levels and their point thresholds\n"
                "`!levels`"
            ),
            inline=False
        )

        embed.add_field(
            name="!setchannel",
            value=(
                "Set the channel for level up notifications  🔒 Admin only\n"
                "`!setchannel` `!setchannel #channel`"
            ),
            inline=False
        )
 
        embed.set_footer(text="PRR Level Bot  •  !help for assistance")
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Help(bot))