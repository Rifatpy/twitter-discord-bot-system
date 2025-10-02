# discord_bot/commands/filters.py
import discord
from discord.ext import commands
from backend.db.mongo import db

# ✅ Allowed event types
VALID_EVENT_TYPES = {"tweet", "reply", "retweet", "follow", "profile_update"}


class Filters(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="filters")
    @commands.has_permissions(administrator=True)
    async def filters(self, ctx):
        """Show currently active event type filters for this server (Admin only)"""
        server_doc = await db.servers.find_one({"server_id": ctx.guild.id})
        filters = server_doc.get("filters", []) if server_doc else []

        if not filters:
            embed = discord.Embed(
                title="📡 Active Filters",
                description="No filters set — all event types are being delivered.",
                color=discord.Color.blue()
            )
        else:
            embed = discord.Embed(
                title="📡 Active Filters",
                description=", ".join(filters),
                color=discord.Color.green()
            )

        await ctx.send(embed=embed)

    @commands.command(name="filter")
    @commands.has_permissions(administrator=True)
    async def filter(self, ctx, *event_types):
        """
        Set allowed event type filters for this server (Admin only).
        If no event types are given, show valid event type options.
        """
        if not event_types:
            embed = discord.Embed(
                title="⚠️ Missing Event Types",
                description="You must provide event types to filter.\n\n"
                            f"👉 **Valid options:** {', '.join(VALID_EVENT_TYPES)}",
                color=discord.Color.orange()
            )
            await ctx.send(embed=embed)
            return

        chosen = set(e.lower() for e in event_types)
        invalid = chosen - VALID_EVENT_TYPES
        valid = chosen & VALID_EVENT_TYPES

        if invalid:
            embed = discord.Embed(
                title="⛔ Invalid Event Types",
                description=f"Invalid: {', '.join(invalid)}\n\n"
                            f"✅ Valid options: {', '.join(VALID_EVENT_TYPES)}",
                color=discord.Color.red()
            )
            await ctx.send(embed=embed)
            return

        await db.servers.update_one(
            {"server_id": ctx.guild.id},
            {"$set": {"filters": list(valid)}},
            upsert=True
        )

        embed = discord.Embed(
            title="✅ Filters Updated",
            description=", ".join(valid),
            color=discord.Color.green()
        )
        await ctx.send(embed=embed)

    @commands.command(name="clearfilters")
    @commands.has_permissions(administrator=True)
    async def clear_filters(self, ctx):
        """Clear all event filters (Admin only)"""
        result = await db.servers.update_one(
            {"server_id": ctx.guild.id},
            {"$unset": {"filters": ""}}
        )

        if result.modified_count > 0:
            embed = discord.Embed(
                title="✅ Filters Cleared",
                description="Now delivering **all event types**.",
                color=discord.Color.green()
            )
        else:
            embed = discord.Embed(
                title="ℹ️ No Filters Found",
                description="There were no filters set for this server.",
                color=discord.Color.blue()
            )

        await ctx.send(embed=embed)

    # Handle missing permissions gracefully
    @filters.error
    @filter.error
    @clear_filters.error
    async def filters_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            embed = discord.Embed(
                title="⛔ Permission Denied",
                description="You need to be a **server administrator** to use this command.",
                color=discord.Color.red()
            )
            await ctx.send(embed=embed)


async def setup(bot):
    await bot.add_cog(Filters(bot))
