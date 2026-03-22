import discord

class StatsView(discord.ui.View):
    def __init__(self, pages):
        super().__init__()
        self.pages = pages          # list of embed
        self.current_page = 0

    @discord.ui.button(label="◀ Sebelumnya", style=discord.ButtonStyle.secondary)
    async def prev_button(self, interaction, button):
        self.current_page -= 1
        self.update_buttons()
        await interaction.response.edit_message(embed=self.pages[self.current_page], view=self)

    @discord.ui.button(label="Berikutnya ▶", style=discord.ButtonStyle.primary)
    async def next_button(self, interaction, button):
        self.current_page += 1
        self.update_buttons()
        await interaction.response.edit_message(embed=self.pages[self.current_page], view=self)

    def update_buttons(self):
        # Disable tombol kalau sudah di ujung
        self.prev_button.disabled = self.current_page == 0
        self.next_button.disabled = self.current_page == len(self.pages) - 1