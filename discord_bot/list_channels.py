import os
import discord
from discord.ext import commands

# --- Intents ---
intents = discord.Intents.default()
intents.guilds = True
intents.messages = True

bot = commands.Bot(command_prefix="$", intents=intents)

# Load Discord bot token from environment variable
BOT_TOKEN = os.getenv("DISCORD_TOKEN")

if BOT_TOKEN is None:
    raise ValueError("⚠️ Discord token not found! Please set the DISCORD_TOKEN environment variable.")

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")
    print("📋 Listing servers and channels:")

    for guild in bot.guilds:
        print(f"\n🔹 Server: {guild.name} (ID: {guild.id})")
        for channel in guild.text_channels:
            print(f"   📝 Channel: {channel.name} (ID: {channel.id})")

    await bot.close()  # Exit after printing

if __name__ == "__main__":
    bot.run(BOT_TOKEN)
