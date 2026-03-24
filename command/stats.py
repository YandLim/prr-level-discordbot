"""UserStats class is y!stats command for tracking specific user Prr level status"""

# Importing libraries and modules
from discord.ext import commands
from utils import database, view
from utils.embeds import StatsEmbed
import discord
import logging

# Setup log
log = logging.getLogger(__name__)

# Main stats command class
class UserStats(commands.Cog):
    # Setup
    def __init__(self, bot):
        log.info("Calling stats command")
        self.bot = bot
        self.stat = StatsEmbed()


    @commands.command()
    async def stats(self, ctx, target: discord.Member = None):
        pages = []

        if target:
            target_user_id = target.id
            sql_search = f"(user1_id = {target_user_id} OR user2_id = {target_user_id}) AND guild_id = {ctx.guild.id}" 
        else:
            target_user_id = ctx.author.id
            sql_search = f"user1_id = {target_user_id} OR user2_id = {target_user_id}"

        database_data = database.check_data("*", sql_search)

        if not database_data:
            await ctx.send(f"Unfortunately, {self.bot.get_user(target_user_id).display_name} has no record")
            return

        # Hitung total pages
        per_page = 5
        total_pages = (len(database_data) + per_page - 1) // per_page  # atau math.ceil

        # Looping per page
        for i in range(0, len(database_data), per_page):
            data_chunk = database_data[i:i + per_page]  # ambil 5 data
            page_number = i // per_page + 1
            
            embed = await self.stat.build_embed(ctx, self.bot, self.bot.get_user(target_user_id).display_name, data_chunk, page_number, total_pages, target_user_id)
            pages.append(embed)

        if len(database_data) < 6:
            await ctx.send(embed=pages[0])
            return
        
        await ctx.send(embed=pages[0], view=view.StatsView(pages))
        return
    
    @stats.error
    async def stats_error(self, ctx, error):
        if isinstance(error, commands.BadArgument):
            await ctx.send("❌ Format salah! Gunakan `r!stats` atau `r!stats @user`")
        else:
            log.error(f"Stats command error: {error}")

# Bot setup
async def setup(bot):
    await bot.add_cog(UserStats(bot))

