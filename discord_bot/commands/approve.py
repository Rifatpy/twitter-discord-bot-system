# discord_bot/commands/approve.py
from discord.ext import commands
from backend.db.mongo import db


@commands.command(name="approve")
async def approve(ctx):
    """Approve this server to start receiving events."""
    server_id = ctx.guild.id

    await db.servers.update_one(
        {"server_id": server_id},
        {"$set": {"approved": True, "channel_id": ctx.channel.id}},
        upsert=True,
    )

    await ctx.send("✅ This server has been approved and linked to this channel.")


async def setup(bot):
    bot.add_command(approve)
