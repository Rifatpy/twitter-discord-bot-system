# backend/event_router.py
import asyncio
from backend.db.mongo import db

# Embed builders
from discord_bot.embeds.tweet_embed import build_tweet_embed
from discord_bot.embeds.profile_update_embed import build_profile_update_embed
from discord_bot.embeds.follow_embed import build_follow_embed
from discord_bot.embeds.retweet_embed import build_retweet_embed
from discord_bot.embeds.reply_embed import build_reply_embed


async def save_event(event: dict):
    """
    Save a normalized event into MongoDB 'events' collection.
    """
    await db.events.insert_one(event)
    print(f"✅ Event saved to DB: {event['type']} for @{event.get('user')}")


async def process_events(bot):
    """
    Poll events from MongoDB and route them to the correct Discord channel
    with the appropriate embed, applying subscription and filter rules.
    """
    print("▶️ Event router started")

    while True:
        # 🔄 Poll DB for new events
        event = await db.events.find_one_and_delete({})
        if not event:
            await asyncio.sleep(1)
            continue

        print(f"📥 Processing event: {event}")

        # 🔎 Fetch server document
        server_doc = await db.servers.find_one({"server_id": 1422106290393579540})
        print(f"🔎 Server doc: {server_doc}")

        if not server_doc or not server_doc.get("approved"):
            print("⛔ Server not approved or missing")
            continue

        # ✅ Subscription filter
        subscriptions = server_doc.get("subscriptions", [])
        if event["user"] not in subscriptions:
            print(f"⏭️ Skipping event for @{event['user']} (not in subscriptions)")
            continue

        # ✅ Event-type filter
        filters = server_doc.get(
            "event_filters",
            ["tweet", "reply", "retweet", "follow", "profile_update"],  # default = all
        )
        if event["type"] not in filters:
            print(f"⏭️ Skipping {event['type']} event (filtered out: {filters})")
            continue

        # 🎯 Resolve channel
        channel_id = server_doc.get("channel_id")
        channel = bot.get_channel(channel_id)
        print(f"🎯 Channel resolved: {channel}")

        if not channel:
            print(f"❌ Could not resolve channel with id {channel_id}")
            continue

        # 🖼️ Choose embed builder
        embed = None
        try:
            if event["type"] == "tweet":
                embed = build_tweet_embed(event)
            elif event["type"] == "profile_update":
                embed = build_profile_update_embed(event)
            elif event["type"] == "follow":
                embed = build_follow_embed(event)
            elif event["type"] == "retweet":
                embed = build_retweet_embed(event)
            elif event["type"] == "reply":
                embed = build_reply_embed(event)
        except Exception as e:
            print(f"❌ Error building embed for {event['type']}: {e}")
            continue

        # 📩 Send embed to Discord
        if embed:
            await channel.send(embed=embed)
            print(f"📩 Sent {event['type']} embed to #{channel.name}")
