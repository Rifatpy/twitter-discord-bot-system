# fake_events.py
import asyncio
from backend.normalizer import (
    normalize_tweet,
    normalize_profile_update,
    normalize_follow,
    normalize_retweet,
    normalize_reply,
)
from backend.event_router import save_event


async def main():
    # Tweet event
    await save_event(
        normalize_tweet({
            "user": "elonmusk",
            "text": "Hello world",
            "id": "12345",
            "created_at": "2025-09-30T17:00:00Z",
            "avatar_url": "https://pbs.twimg.com/profile_images/elon.jpg"
        })
    )

    # Profile update event
    await save_event(
        normalize_profile_update({
            "user": "elonmusk",
            "created_at": "2025-09-30T17:05:00Z",
            "avatar_url": "https://pbs.twimg.com/profile_images/elon.jpg"
        })
    )

    # Follow event
    await save_event(
        normalize_follow({
            "user": "elonmusk",
            "created_at": "2025-09-30T17:10:00Z"
        })
    )

    # Retweet event
    await save_event(
        normalize_retweet({
            "user": "elonmusk",
            "text": "Retweeting something cool",
            "created_at": "2025-09-30T17:15:00Z"
        })
    )

    # Reply event
    await save_event(
        normalize_reply({
            "user": "elonmusk",
            "text": "This is a reply to someone",
            "created_at": "2025-09-30T17:20:00Z"
        })
    )


if __name__ == "__main__":
    asyncio.run(main())
