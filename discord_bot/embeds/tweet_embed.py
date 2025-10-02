import discord

def build_tweet_embed(event):
    embed = discord.Embed(
        title=f"New Tweet from @{event['user']}",
        description=event.get("text", ""),
        url=event.get("url"),
        color=discord.Color.blue()
    )
    embed.set_author(name=event["user"], icon_url=event.get("avatar_url") or discord.utils.MISSING)
    embed.set_footer(text=f"Posted at {event.get('created_at', 'unknown time')}")

    # Extra fields
    embed.add_field(name="Likes ❤️", value=str(event.get("likes", 0)), inline=True)
    embed.add_field(name="Retweets 🔁", value=str(event.get("retweets", 0)), inline=True)

    return embed
