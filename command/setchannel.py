"""SetChannel class is y!setchannel command for set default channel prr bot will use to announcing something"""

# Importing libraries and modules
from discord.ext import commands
from utils import database
import discord
import logging

log = logging.getLogger(__name__)

# Main class 
class SetChannel(commands.Cog):
    def __init__(self, bot):
        log.info("Calling setchannel command")
        self.bot = bot


    @commands.command()
    @commands.has_permissions(administrator=True)
    async def setchannel(self, ctx, channel: discord.TextChannel = None) -> None:
        if channel is None:
            channel = ctx.channel

        channel_id = channel.id

        sql_command = f"log_channel_id = {channel_id}"
        database.update_guild_settings(sql_command, ctx.guild.id)

        await ctx.send(f"Done, now the default channel is <#{channel_id}>")


    @setchannel.error
    async def stats_error(self, ctx, error):
        if isinstance(error, commands.BadArgument):
            await ctx.send("❌ Wrong format! Use `r!setchannel` or `r!setchannel #channel`")

        elif isinstance(error, commands.MissingPermissions):
            await ctx.send("❌ You need **Administrator** permission to use this command.")

        else:
            log.error(f"Stats command error: {error}")

# Bot setup
async def setup(bot):
    await bot.add_cog(SetChannel(bot))
