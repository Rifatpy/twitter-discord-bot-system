# discord_bot/commands/help.py
import discord
from discord.ext import commands

class Help(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="help")
    async def help_command(self, ctx):
        """Show help embed with all commands."""

        embed = discord.Embed(
            title="📖 Twitter Monitor Bot — Help",
            description="Here are the available commands:",
            color=discord.Color.blue()
        )

        # Admin commands
        embed.add_field(
            name="🔑 Admin",
            value=(
                "`!approve` — Approve this server for monitoring\n"
                "`!filter <types>` — Set event filters (tweet, reply, retweet, follow, profile_update)\n"
                "`!clear` — Clear all queued events"
            ),
            inline=False
        )

        # Subscription commands
        embed.add_field(
            name="📡 Subscriptions",
            value=(
                "`!subscribe <username>` — Subscribe to a Twitter account\n"
                "`!unsubscribe <username>` — Unsubscribe from a Twitter account\n"
                "`!monitor` — Show current monitored accounts"
            ),
            inline=False
        )

        # Utility
        embed.add_field(
            name="ℹ️ Utility",
            value="`!help` — Show this help message",
            inline=False
        )

        embed.set_footer(text="Twitter → Discord Monitor Bot")

        await ctx.send(embed=embed)


async def setup(bot):
    await bot.add_cog(Help(bot))
