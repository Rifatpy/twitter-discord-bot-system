import discord
from discord.ext import commands
from backend.db.mongo import db


class Status(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="status")
    @commands.has_permissions(administrator=True)
    async def status(self, ctx):
        """Show current subscriptions, filters, approval state, and target channel for this server."""
        server_doc = await db.servers.find_one({"server_id": ctx.guild.id})

        if not server_doc:
            await ctx.send("⚠️ This server is not registered in the database.")
            return

        subs = server_doc.get("subscriptions", [])
        filters = server_doc.get(
            "event_filters", ["tweet", "reply", "retweet", "follow", "profile_update"]
        )
        approved = server_doc.get("approved", False)
        channel_id = server_doc.get("channel_id")
        channel = self.bot.get_channel(channel_id) if channel_id else None

        embed = discord.Embed(
            title="📊 Server Status",
            description=f"Server: **{ctx.guild.name}**",
            color=discord.Color.green() if approved else discord.Color.red()
        )
        embed.add_field(
            name="Approval",
            value="✅ Approved" if approved else "❌ Not Approved",
            inline=False
        )
        embed.add_field(
            name="Subscriptions",
            value=", ".join(subs) if subs else "None",
            inline=False
        )
        embed.add_field(
            name="Event Filters",
            value=", ".join(filters) if filters else "None",
            inline=False
        )
        embed.add_field(
            name="Target Channel",
            value=channel.mention if channel else "❌ Not Set",
            inline=False
        )
        embed.set_footer(text=f"Server ID: {ctx.guild.id}")

        await ctx.send(embed=embed)


async def setup(bot):
    await bot.add_cog(Status(bot))
