from dotenv import load_dotenv
import os

load_dotenv()

log_folder = "attachment/log"
os.makedirs(log_folder, exist_ok=True)
LOG_PATH = os.path.join(log_folder, "prr_bot.log")

BOT_TOKEN = os.getenv("TOKEN")

DB_HOST = os.getenv("HOST")
DB_USER = os.getenv("USER")
DB_PASS = os.getenv("PASS")
DB_NAME = os.getenv("DATABASE")

PRR_LEVELS = {
    1: {"name": "Solo Queue",         "threshold": 0,     "color": 0x9ca3af, "emote": "👤"},
    2: {"name": "Lobby Stranger",     "threshold": 500,   "color": 0x6b7280, "emote": "🚪"},
    3: {"name": "Party Member",       "threshold": 1000,  "color": 0x34d399, "emote": "🎉"},
    4: {"name": "Trusted Ally",       "threshold": 4000,  "color": 0x60a5fa, "emote": "🤝"},
    5: {"name": "Cosmic Duo",         "threshold": 10000, "color": 0xa78bfa, "emote": "🌌"},
    6: {"name": "Legendary Bond",     "threshold": 20000, "color": 0xffd700, "emote": "💎"},
    7: {"name": "Get Some Life Guys", "threshold": 35000, "color": 0xf87171, "emote": "💀"},
}