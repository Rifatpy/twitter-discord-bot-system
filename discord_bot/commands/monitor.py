# discord_bot/commands/monitor.py
from discord.ext import commands
from backend.db.mongo import db

@commands.command(name="monitor")
async def monitor(ctx, action: str = None, username: str = None):
    """
    Manage or view monitored Twitter accounts.
    Usage:
      !monitor               -> Show current subscriptions
      !monitor add <user>    -> Add a subscription
      !monitor remove <user> -> Remove a subscription
    """
    server_id = ctx.guild.id
    server_doc = await db.servers.find_one({"server_id": server_id})

    if not server_doc:
        await ctx.send("⚠️ This server is not in the database yet. Use !approve first.")
        return

    # No args → show subscriptions
    if action is None:
        subs = server_doc.get("subscriptions", [])
        if not subs:
            await ctx.send("📭 No subscriptions for this server yet.")
        else:
            sub_list = ", ".join(subs)
            await ctx.send(f"📡 Currently monitoring: {sub_list}")
        return

    # Add subscription
    if action.lower() == "add" and username:
        if username in server_doc.get("subscriptions", []):
            await ctx.send(f"⚠️ Already monitoring **{username}**.")
        else:
            await db.servers.update_one(
                {"server_id": server_id},
                {"$addToSet": {"subscriptions": username}}
            )
            await ctx.send(f"✅ Now monitoring **{username}**.")

    # Remove subscription
    elif action.lower() == "remove" and username:
        if username not in server_doc.get("subscriptions", []):
            await ctx.send(f"⚠️ Not monitoring **{username}**.")
        else:
            await db.servers.update_one(
                {"server_id": server_id},
                {"$pull": {"subscriptions": username}}
            )
            await ctx.send(f"🗑️ Stopped monitoring **{username}**.")

    else:
        await ctx.send("⚠️ Usage: `!monitor`, `!monitor add <user>`, or `!monitor remove <user>`")

async def setup(bot):
    bot.add_command(monitor)
