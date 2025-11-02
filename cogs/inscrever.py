import discord
from discord import app_commands
from discord.ext import commands

class Inscrever(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(
        name="inscrever",
        description="Inscrever-se no sorteio"
    )
    async def inscrever(self, interaction: discord.Interaction):
        user = interaction.user
        await interaction.response.send_message(
            f"{user.mention} usou /inscrever",
            ephemeral=False
        )

async def setup(bot: commands.Bot):
    await bot.add_cog(Inscrever(bot))
