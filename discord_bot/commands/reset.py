import discord
from discord.ext import commands
from backend.db.mongo import db


class Reset(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="resetfilters")
    @commands.has_permissions(administrator=True)
    async def reset_filters(self, ctx):
        """Reset event filters to default (all event types)."""
        default_filters = ["tweet", "reply", "retweet", "follow", "profile_update"]
        await db.servers.update_one(
            {"server_id": ctx.guild.id},
            {"$set": {"event_filters": default_filters}},
            upsert=True
        )
        await ctx.send("🔄 Event filters have been reset to default (all enabled).")

    @commands.command(name="resetsubs")
    @commands.has_permissions(administrator=True)
    async def reset_subs(self, ctx):
        """Clear all subscriptions for this server."""
        await db.servers.update_one(
            {"server_id": ctx.guild.id},
            {"$set": {"subscriptions": []}},
            upsert=True
        )
        await ctx.send("🗑️ All subscriptions have been cleared.")


async def setup(bot):
    await bot.add_cog(Reset(bot))
