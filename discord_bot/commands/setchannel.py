# discord_bot/commands/setchannel.py
import discord
from discord.ext import commands
from backend.db.mongo import db


class SetChannel(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="setchannel")
    @commands.has_permissions(administrator=True)
    async def set_channel(self, ctx, channel: discord.TextChannel = None):
        """
        Set the channel where Twitter updates will be posted.
        Usage: !setchannel #channel
        """
        if channel is None:
            channel = ctx.channel  # Default to the channel where the command was run

        await db.servers.update_one(
            {"server_id": ctx.guild.id},
            {"$set": {"channel_id": channel.id}},
            upsert=True,
        )

        await ctx.send(f"✅ Twitter updates will now be sent to {channel.mention}")


async def setup(bot):
    await bot.add_cog(SetChannel(bot))
