"""VoiceTracker class function for tracking voice chat in/out activity while
tracking every pair point"""

# Importing libraries and modules
from discord.ext import commands, tasks
from itertools import combinations
from datetime import datetime
from utils import database, levels
from utils.embeds import VoiceTrackerEmbed
import discord
import logging

# Setup log
log = logging.getLogger(__name__)

# Main class
class VoiceTracker(commands.Cog):
    # Setup
    def __init__(self, bot):
        log.info("VoiceTracker is running ... ")
        self.bot = bot
        self.active_session = {}
        self.voice_embed = VoiceTrackerEmbed()

    # Start calculate_points function when VoiceTracker class is called
    async def cog_load(self):
        log.info("cog_load is called")
        self.calculate_points.start()

    # Stop calculate_points function when VoiceTracker class is stopped
    async def cog_unload(self):
        log.info("cog_unload is called")
        self.calculate_points.stop()

    # Activate session when someone join discord
    def handle_join(self, member: discord.Member, channel: discord.VoiceChannel) -> None:
        self.active_session[member.id] = {
            "join_time": datetime.now(),
            "channel_id": channel.id
        }

        log.debug(f"[JOIN] {member.name} -> {channel.name}")

    # Remove left member from active session
    def handle_leave(self, member: discord.Member, channel: discord.VoiceChannel) -> None:
        session = self.active_session.pop(member.id, None)
        if session:
            duration = datetime.now() - session["join_time"]
            log.debug(f"[LEAVE] {member.name} -> {channel.name} | Duration: {str(duration).split('.')[0]}")


    # Filter bot and human member
    def member_type_list(self, members: list[discord.Member]) -> tuple[list[int], list[int]]:
        human_member = []
        bot_member = []
        try:
            # Looping through every active member
            for member in members:
                if member.bot == True:
                    bot_member.append(member.id) 
                else:
                    human_member.append(member.id)

        except Exception as e:
            log.error(f"Error occured while running member_type_list: {e}")
            raise

        return human_member, bot_member
    
    # Sort every pair id
    def pair_sorted_ids(self, all_member: list, human: list, bot: list) -> tuple[list[tuple], bool]:
        """The logic: If only two person in a voice channel, that pair gain point boost.
        If there are 3 but 1 is bot, and 2 other is human, They also gain boost. Other than that
        They gain no boost. | 
        Pairing logic example: Member A, B, C, D. | Pair: AB, AC, AD, BC, BD, CD | 
        Exception: Bot can't be paired with another bot."""

        try:
            # Define boost status
            boost_status = True if (len(all_member) == 3 and len(bot) == 1) or len(all_member) == 2 else False

            # Make pair from all member and sort from bigger ID to smaller ID
            member_pairs = list(combinations(all_member, 2))
            sorted_id = [tuple(sorted([mem_a, mem_b])) for mem_a, mem_b in member_pairs]

            # Checking if there are bot paired with another bot
            verified_pair = []
            for pair in sorted_id:
                user_a = self.bot.get_user(pair[0])
                user_b = self.bot.get_user(pair[1])

                # If both are bot, continue. Else, count as legit pair
                if user_a.bot and user_b.bot:
                    continue
                verified_pair.append(pair)

        except Exception as e:
            log.error(f"Error occured while running pair_sorted_ids: {e}")
            raise
            
        return verified_pair, boost_status
        
    # Calculate points from pairs
    def point_calculation(self, sorted_id: list, boost_status: bool) -> dict:
        # 1.5 point/minute if gain boost point. If not, 1 point/minute
        point = 1.5 if boost_status is True else 1.0
        try:
            # Loop through every pairs.
            pair_point = {pair: point for pair in sorted_id}
        except Exception as e:
            log.error(f"Error occured while running point_calculation: {e}")
            raise

        return pair_point
    
    # Update database after processing data
    async def update_db_point(self, guild_id: int, points: int) -> None:
        minute = 1
        try:
            # Loop throgh every pair
            for pair_id, point in points.items():
                # Get pair points and total minute from database
                fetch_result = database.check_data("points, total_minutes, level", f"user1_id = {pair_id[0]} AND user2_id = {pair_id[1]}")

                # If no result make new one
                if not fetch_result:
                    database.db_new_row(guild_id, pair_id[0], pair_id[1], point, minute, 0)
                    return

                # Save fetch result into variables
                current_level = fetch_result[0]["level"]
                total_point = fetch_result[0]["points"] + point
                total_minutes = fetch_result[0]["total_minutes"]
                updated_level = levels.get_level(total_point)
                
                # Sum current point and total minutes from database with recent
                update_point_sql = f"points = {total_point}"
                update_minutes_sql = f"total_minutes = {total_minutes + minute}"
                update_level_sql = f"level = {updated_level['level']}"

                # Update database
                database.update_exist_db(pair_id[0], pair_id[1], f"{update_point_sql}, {update_minutes_sql}, {update_level_sql}")

                if current_level != updated_level["level"]:
                    channel = database.get_guild_settings(guild_id)

                    if channel is None:
                        channel = self.voice_embed.get_fallback_channel(guild_id)

                    embeddings = self.voice_embed.build_level_up_embed(pair_id[0], pair_id[1], current_level, updated_level, total_point)
                    await channel.send(embed=embeddings)
            
        except Exception as e:
            log.error(f"Error occured while running update_db_point: {e}")
            raise

        return


    # Calculate point from active member in voice channel every 1 minute
    @tasks.loop(minutes=1)
    async def calculate_points(self):
        # If no session is active, return
        if not self.active_session:
            return
        
        log.debug(f"Start point calculation for {len(self.bot.guilds)} server")

        try:
            # Checking every server that bot join
            for guild in self.bot.guilds:
                # Checking every voice channen in the server
                for channel in guild.voice_channels:
                    point_boost_status = False

                    # If no one in current voice channel, skip
                    members = channel.members
                    if len(members) == 0:
                        continue

                    # Filtering and get bot and human member id
                    human_member, bot_member = self.member_type_list(members)
                    connected_member = human_member + bot_member
                    if len(human_member) == 0 or len(connected_member) == 1:
                        continue

                    # Pairing everyone 
                    sorted_id, point_boost_status = self.pair_sorted_ids(connected_member, human_member, bot_member)

                    # Calculate every pair points and update the database
                    pair_points = self.point_calculation(sorted_id, point_boost_status)
                    await self.update_db_point(guild.id, pair_points)

        except Exception as e:
            log.error(f"Error occured while running calculate_points function: {e}")
            raise

        log.debug("Done calculating point from every server")
        return


    # Tracking in/out activity from voice channel
    @commands.Cog.listener()
    async def on_voice_state_update(self, member, before, after):
        # Define what is join and leave
        join = before.channel is None and after.channel is not None
        leave = before.channel is not None and after.channel is None

        # Call join and leave handler
        if join:
            self.handle_join(member, after.channel)
        elif leave:
            self.handle_leave(member, before.channel)


# Bot setup
async def setup(bot):
    await bot.add_cog(VoiceTracker(bot))
    