# discord_bot/commands/clear.py
from discord.ext import commands
from backend.db.mongo import db


class ClearEvents(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="clear")
    @commands.has_permissions(administrator=True)
    async def clear_events(self, ctx):
        """
        Clear all queued Twitter events from the database.
        Usage: !clear
        """
        result = await db.events.delete_many({})
        await ctx.send(f"🗑️ Cleared {result.deleted_count} events from the queue.")


async def setup(bot):
    await bot.add_cog(ClearEvents(bot))
