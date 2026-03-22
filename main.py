"""Main file to run the Prr Level Bot program"""

# Importing libraries and modules
import logging
from utils import config
from core import bot
import asyncio

# Add log handler 
log_path = config.LOG_PATH
handler = logging.FileHandler(filename=log_path, encoding='utf-8', mode='a')
logging.basicConfig(
    level=logging.DEBUG,
    handlers=[handler, logging.StreamHandler()],
    format='%(asctime)s - %(name)s - [%(levelname)s] - %(message)s'
)

if __name__ == "__main__":
    asyncio.run(bot.main(handler))
