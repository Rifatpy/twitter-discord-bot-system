# discord_bot/subscriber_bot.py
import os
import discord
from discord.ext import commands
from backend.event_router import process_events
from dotenv import load_dotenv  # ✅ import dotenv

# Load environment variables
load_dotenv()

# Intents
intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.messages = True


class SubscriberBot(commands.Bot):
    def __init__(self):
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        # Try loading command extensions (not fatal if missing)
        for ext in (
            "discord_bot.commands.monitor",
            "discord_bot.commands.approve",
            "discord_bot.commands.filter",
            "discord_bot.commands.filters",
            "discord_bot.commands.subscribe",
            "discord_bot.commands.reset",
            "discord_bot.commands.status",
            "discord_bot.commands.setchannel",
            "discord_bot.commands.clear",
            "discord_bot.commands.help",
        ):
            try:
                await self.load_extension(ext)
                print(f"✅ Loaded extension {ext}")
            except Exception as e:
                print(f"⚠️ Could not load extension {ext}: {e}")

        # Start Mongo-backed event router in background
        self.loop.create_task(process_events(self))


# instantiate bot (no extra args needed)
bot = SubscriberBot()


@bot.event
async def on_ready():
    print(f"✅ Subscriber Bot logged in as {bot.user}")


if __name__ == "__main__":
    BOT_TOKEN = os.getenv("SUBSCRIBER_BOT_TOKEN")  # ✅ read from .env
    if not BOT_TOKEN:
        raise ValueError("❌ No SUBSCRIBER_BOT_TOKEN found in environment or .env file")
    bot.run(BOT_TOKEN)
