# discord_bot/admin_bot.py
import os
import discord
from discord.ext import commands
from discord import app_commands
from backend.db.mongo import db
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Intents
intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)  # Prefix unused, using slash cmds


# 🛠️ Approve Server
@bot.tree.command(name="approve_server", description="Approve a server to receive events")
@app_commands.checks.has_permissions(administrator=True)
async def approve_server(interaction: discord.Interaction, server_id: int):
    await db.servers.update_one(
        {"server_id": server_id},
        {"$set": {"approved": True}},
        upsert=True
    )
    await interaction.response.send_message(
        f"✅ Server `{server_id}` approved.", ephemeral=True
    )


# ⛔ Suspend Server
@bot.tree.command(name="suspend_server", description="Suspend a server from receiving events")
@app_commands.checks.has_permissions(administrator=True)
async def suspend_server(interaction: discord.Interaction, server_id: int):
    await db.servers.update_one(
        {"server_id": server_id},
        {"$set": {"approved": False}}
    )
    await interaction.response.send_message(
        f"⛔ Server `{server_id}` suspended.", ephemeral=True
    )


# 📊 Set Server Limit
@bot.tree.command(name="set_limit", description="Set a max number of tracked accounts for a server")
@app_commands.checks.has_permissions(administrator=True)
async def set_limit(interaction: discord.Interaction, server_id: int, limit: int):
    await db.servers.update_one(
        {"server_id": server_id},
        {"$set": {"limit": limit}},
        upsert=True
    )
    await interaction.response.send_message(
        f"📌 Server `{server_id}` now limited to `{limit}` accounts.", ephemeral=True
    )


# 🌍 Global Status
@bot.tree.command(name="global_status", description="Show global system stats")
async def global_status(interaction: discord.Interaction):
    total_servers = await db.servers.count_documents({})
    approved_servers = await db.servers.count_documents({"approved": True})
    total_subs = 0

    async for s in db.servers.find({}):
        total_subs += len(s.get("subscriptions", []))

    embed = discord.Embed(
        title="📊 Global Status",
        color=discord.Color.gold()
    )
    embed.add_field(name="Total Servers", value=str(total_servers))
    embed.add_field(name="Approved Servers", value=str(approved_servers))
    embed.add_field(name="Total Subscriptions", value=str(total_subs))

    await interaction.response.send_message(embed=embed, ephemeral=True)


# 🔑 Startup
@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"✅ Admin Bot logged in as {bot.user}")


if __name__ == "__main__":
    BOT_TOKEN = os.getenv("ADMIN_BOT_TOKEN")  # ✅ Secure from .env
    if not BOT_TOKEN:
        raise ValueError("❌ No ADMIN_BOT_TOKEN found in .env file")
    bot.run(BOT_TOKEN)
