import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get the token from the .env file
TOKEN = os.getenv("DISCORD_TOKEN")

# Check if token loaded properly
if TOKEN is None:
    raise ValueError("❌ Bot token not found. Make sure DISCORD_TOKEN is set in your .env file.")

# Bot setup
intents = discord.Intents.default()
intents.message_content = True  # Needed for reading messages
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

@bot.command()
async def hello(ctx):
    await ctx.send("Hello! I’m alive! 🐍")

# Run the bot
bot.run(TOKEN)
