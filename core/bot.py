"""Main setup file to run the program"""

# Importing libraries and modules
from discord.ext import commands
import utils.config as config
import discord
import logging

# Setup log
log = logging.getLogger(__name__)

# Get Discord bot token from config.py
token = config.BOT_TOKEN

# Setup Discord bot auth
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

# Setup bot's prefix

# Main function to run the bot
async def main(log_handler):
    bot = commands.Bot(command_prefix="r!", intents=intents, log_handler=log_handler, log_level=logging.DEBUG, help_command=None)
    async with bot:
        # Call VoiceTracker function from voice_tracker.py in the background
        await bot.load_extension("core.voice_tracker")
        await bot.load_extension("command.stats")
        await bot.load_extension("command.leaderboard")
        await bot.load_extension("command.setchannel")
        await bot.load_extension("command.levels")
        await bot.load_extension("command.help")

        log.info("Starting bot ... ")

        # Start the bot
        await bot.start(token=token)
