import discord

def build_profile_update_embed(event):
    embed = discord.Embed(
        title=f"Profile Update for @{event['user']}",
        description="The profile was updated.",
        color=discord.Color.orange()
    )
    embed.set_author(name=event["user"], icon_url=event.get("avatar_url") or discord.utils.MISSING)
    embed.set_footer(text=f"Updated at {event.get('created_at', 'unknown time')}")

    # Extra fields
    embed.add_field(name="Name", value=event.get("name", "N/A"), inline=True)
    embed.add_field(name="Bio", value=event.get("bio", "N/A"), inline=False)
    embed.add_field(name="Followers 👥", value=str(event.get("followers", 0)), inline=True)

    return embed
