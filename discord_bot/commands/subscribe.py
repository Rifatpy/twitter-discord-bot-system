import discord
from discord.ext import commands
from backend.db.mongo import db

class Subscribe(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="subscribe")
    async def subscribe(self, ctx, username: str):
        """Subscribe this server to a Twitter username."""
        server_id = ctx.guild.id
        result = await db.servers.update_one(
            {"server_id": server_id},
            {"$addToSet": {"subscriptions": username}}
        )
        if result.modified_count > 0:
            await ctx.send(f"✅ Subscribed to **{username}**")
        else:
            await ctx.send(f"ℹ️ Already subscribed to **{username}**")

    @commands.command(name="unsubscribe")
    async def unsubscribe(self, ctx, username: str):
        """Unsubscribe this server from a Twitter username."""
        server_id = ctx.guild.id
        result = await db.servers.update_one(
            {"server_id": server_id},
            {"$pull": {"subscriptions": username}}
        )
        if result.modified_count > 0:
            await ctx.send(f"✅ Unsubscribed from **{username}**")
        else:
            await ctx.send(f"⚠️ Not subscribed to **{username}**")

async def setup(bot):
    await bot.add_cog(Subscribe(bot))
