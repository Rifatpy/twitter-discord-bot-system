import discord

def build_follow_embed(event):
    embed = discord.Embed(
        title=f"@{event['user']} got a new follower!",
        description=event.get("text", ""),
        color=discord.Color.green()
    )
    embed.set_author(name=event["user"], icon_url=event.get("avatar_url") or discord.utils.MISSING)
    embed.set_footer(text=f"At {event.get('created_at', 'unknown time')}")

    embed.add_field(name="Followers 👥", value=str(event.get("followers", 0)), inline=True)

    return embed
