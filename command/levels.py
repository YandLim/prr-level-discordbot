from utils.embeds import LevelEmbed
from discord.ext import commands
from utils import config

class LevelList(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.level_embed = LevelEmbed()
        self.levels = config.PRR_LEVELS

    @commands.command()
    async def level_list(self, ctx):
        embed = await self.level_embed.levels(self.levels)
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(LevelList(bot))