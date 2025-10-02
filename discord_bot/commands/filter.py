# discord_bot/commands/filter.py
import discord
from discord.ext import commands
from backend.db.mongo import db


class Filter(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="filter")
    @commands.has_permissions(administrator=True)
    async def filter_events(self, ctx, *event_types):
        """
        Set which event types should be delivered to this server.
        Usage: !filter tweet reply retweet follow profile_update
        """
        server_id = ctx.guild.id
        valid_types = ["tweet", "reply", "retweet", "follow", "profile_update"]

        if not event_types:
            # Show current filters
            server_doc = await db.servers.find_one({"server_id": server_id})
            current_filters = server_doc.get("event_filters", valid_types)
            await ctx.send(f"📡 Current filters: {', '.join(current_filters)}")
            return

        # Validate inputs
        selected = [et.lower() for et in event_types if et.lower() in valid_types]
        if not selected:
            await ctx.send(f"⚠️ Invalid event types. Valid options: {', '.join(valid_types)}")
            return

        # Update DB
        await db.servers.update_one(
            {"server_id": server_id},
            {"$set": {"event_filters": selected}},
            upsert=True,
        )

        await ctx.send(f"✅ Updated filters: {', '.join(selected)}")


async def setup(bot):
    await bot.add_cog(Filter(bot))
