"""Level system module for calculating PRR level based on user points"""

# Importing modules
from utils import config

# Get level system data from config
level_system = config.PRR_LEVELS

# Calculate and return level id and level name based on user points
def get_level(user_points: int = None, level: int = None) -> dict:
    if user_points:
        # Loop through every level and check if user points exceed the threshold
        for level_id, data in level_system.items():
            if user_points >= data["threshold"]:
                level = level_id        
    
    current_level_system = level_system[level]
    result = {
        "level": level,
        "level_name": current_level_system["name"],
        "level_color": current_level_system["color"],
        "level_emoji": current_level_system["emote"]
    }
    return result
