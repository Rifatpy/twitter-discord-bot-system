import discord

def build_retweet_embed(event):
    embed = discord.Embed(
        title=f"@{event['user']} retweeted",
        description=event.get("text", "Retweeted something"),
        color=discord.Color.purple()
    )
    embed.set_author(name=event["user"], icon_url=event.get("avatar_url") or discord.utils.MISSING)
    embed.set_footer(text=f"At {event.get('created_at', 'unknown time')}")

    embed.add_field(name="Likes ❤️", value=str(event.get("likes", 0)), inline=True)
    embed.add_field(name="Retweets 🔁", value=str(event.get("retweets", 0)), inline=True)

    return embed
