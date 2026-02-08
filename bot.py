import discord
import os
from dotenv import load_dotenv
from discord.ext import commands

# Chargement des variables d'environnement depuis le fichier .env
load_dotenv()

# Définition des intents (permissions nécessaires pour lire les messages et gérer les membres)
intents = discord.Intents.default()
intents.message_content = True   # Permet de lire le contenu des messages
intents.members = True           # Permet de gérer les membres (utile pour ban, warn, etc.)

print("Lancement du bot...")

# Création du bot avec un préfixe "!" pour les commandes classiques
client = commands.Bot(command_prefix='!', intents=intents)

@client.event
async def on_ready():
    """Événement déclenché quand le bot est prêt et connecté."""
    print("Bot allumé !!")
    try:
        # Synchronisation des commandes slash avec Discord
        synced = await client.tree.sync()
        print(f"Commandes synchronisées avec succès. {len(synced)} commandes synchronisées.")
    except Exception as e:
        print(e)

@client.event
async def on_message(message: discord.Message):
    """Événement déclenché à chaque message reçu."""

    # Ignore les messages envoyés par des bots (y compris lui-même)
    if message.author.bot or message.author == client.user:
        return

    # Si quelqu’un écrit "bonjour", le bot envoie un message privé
    if message.content.lower() == 'bonjour':
        await message.author.send("Salut ! Comment ça va ?")

    # Si quelqu’un écrit "bienvenue", le bot envoie un message dans un canal spécifique
    if message.content.lower() == 'bienvenue':
        welcome_channel = client.get_channel(1469713493111476504)  # Remplace par l’ID de ton canal
        await welcome_channel.send("Bienvenue dans le serveur !")

@client.tree.command(name="test", description="Tester les embeds !")
async def test(interaction: discord.Interaction):
    """Commande slash qui envoie un embed personnalisé."""

    embed = discord.Embed(
        title="Titre de l'embed", 
        description="Ceci est une description d'embed.", 
        color=discord.Color.blue()
    )

    embed.add_field(name="Python", value="Apprendre le Python", inline=False)
    embed.add_field(name="Web", value="Apprendre le Web", inline=False)
    embed.set_footer(text="Ceci est un pied de page d'embed.")

    # ⚠️ Mets une URL complète pour l’image (par ex. https://... et non juste un nom de fichier)
    embed.set_image(url="https://i.pinimg.com/originals/b8/5b/17/b85b17714c58a6a86e95684287409b4d.gif")

    await interaction.response.send_message(embed=embed)

@client.tree.command(name="warnguy", description="Alerter une personne !")
async def warnguy(interaction: discord.Interaction, member: discord.Member, reason: str):
    """Commande slash pour alerter un membre."""
    await interaction.response.send_message(f"{member.mention} a été alerté pour : {reason}")
    await member.send(f"Tu as été alerté pour : {reason}")

@client.tree.command(name="banguy", description="Bannir une personne !")
async def banguy(interaction: discord.Interaction, member: discord.Member, reason: str):
    """Commande slash pour bannir un membre."""
    
    # ⚠️ Envoie le message privé AVANT de bannir, sinon l’utilisateur ne recevra rien
    await member.send(f"Tu as été banni pour : {reason}")
    await member.ban(reason=reason)
    await interaction.response.send_message(f"{member.mention} a été banni pour : {reason}")

@client.tree.command(name="youtube", description="Affiche ma chaîne YouTube !")
async def youtube(interaction: discord.Interaction):
    """Commande slash qui affiche ta chaîne YouTube."""
    await interaction.response.send_message("Voici ma chaîne YouTube : https://www.youtube.com/@tutobot")

# Récupération du token Discord depuis le fichier .env
token = os.getenv("DISCORD_TOKEN")

if token is None:
    raise ValueError("Le token Discord n'est pas défini. Vérifie ton fichier .env")
else:
    print("Token récupéré avec succès.")

# Lancement du bot
client.run(token)
