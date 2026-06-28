import discord
from discord import app_commands
from discord.ext import commands
import requests

# Remplacez par votre Token de bot
TOKEN = 'MTUyMDkwNjIyNjcyNzEyNTEzNA.G-TaNi.VNQXhq0v0HCdikxdUJKWnSbS61BTxz9148F9yw'
WEBHOOK_URL = 'https://discord.com/api/webhooks/1520876972773867730/NzncDFJGVJkV4p54Uh9GOhD3fMAN3NqWfYRDIV6WhEBkDZ52ZeuR4vY8PkjEd2s6ZdE6'

class MyBot(commands.Bot):
    def __init__(self):
        super().__init__(command_prefix="!", intents=discord.Intents.default())

    async def setup_hook(self):
        await self.tree.sync() # Synchronise les slash commands
        print("Commandes synchronisées !")

bot = MyBot()

@bot.tree.command(name="locate", description="Localiser une adresse IP")
@app_commands.describe(ip="L'adresse IP à rechercher")
async def locate(interaction: discord.Interaction, ip: str):
    await interaction.response.send_message(f"Recherche en cours pour {ip}...", ephemeral=True)
    
    # Appel API
    response = requests.get(f"http://ip-api.com/json/{ip}")
    data = response.json()

    if data['status'] == 'fail':
        await interaction.followup.send(f"Erreur : {data['message']}", ephemeral=True)
        return

    # Préparation du message
    embed = discord.Embed(title=f"Localisation : {ip}", color=discord.Color.blue())
    embed.add_field(name="Pays", value=data.get('country', 'N/A'), inline=True)
    embed.add_field(name="Région", value=data.get('regionName', 'N/A'), inline=True)
    embed.add_field(name="Ville", value=data.get('city', 'N/A'), inline=True)
    embed.add_field(name="ISP", value=data.get('isp', 'N/A'), inline=False)

    # Envoi via Webhook
    payload = {"embeds": [embed.to_dict()]}
    requests.post(WEBHOOK_URL, json=payload)
    
    await interaction.followup.send("Résultat envoyé dans le salon iplocator !", ephemeral=True)

bot.run(TOKEN)
