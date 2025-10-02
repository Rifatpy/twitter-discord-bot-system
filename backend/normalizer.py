import random
from datetime import datetime

def _fake_timestamp():
    return datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")

def _fake_id():
    return str(random.randint(10**17, 10**18 - 1))

def normalize_tweet(raw):
    return {
        "type": "tweet",
        "user": raw.get("user", "unknown"),
        "tweet_id": raw.get("id", _fake_id()),
        "text": raw.get("text", ""),
        "url": raw.get(
            "url",
            f"https://twitter.com/{raw.get('user','unknown')}/status/{raw.get('id', _fake_id())}"
        ),
        "created_at": raw.get("created_at", _fake_timestamp()),
        "avatar_url": raw.get("avatar_url", None),
        "like_count": raw.get("like_count", random.randint(0, 5000)),
        "retweet_count": raw.get("retweet_count", random.randint(0, 2000)),
        "reply_count": raw.get("reply_count", random.randint(0, 1000)),
    }

def normalize_profile_update(raw):
    return {
        "type": "profile_update",
        "user": raw.get("user", "unknown"),
        "text": "The profile was updated.",
        "created_at": raw.get("created_at", _fake_timestamp()),
        "avatar_url": raw.get("avatar_url", None),
        "profile_description": raw.get("profile_description", "Tech entrepreneur, engineer, and innovator."),
        "followers_count": raw.get("followers_count", random.randint(1000, 150_000_000)),
        "profile_banner_url": raw.get("profile_banner_url", None),
    }

def normalize_follow(raw):
    return {
        "type": "follow",
        "user": raw.get("user", "unknown"),
        "text": f"{raw.get('user')} just got a new follower!",
        "created_at": raw.get("created_at", _fake_timestamp()),
        "avatar_url": raw.get("avatar_url", None),
        "followers_count": raw.get("followers_count", random.randint(1000, 150_000_000)),
    }

def normalize_retweet(raw):
    return {
        "type": "retweet",
        "user": raw.get("user", "unknown"),
        "tweet_id": raw.get("id", _fake_id()),
        "text": raw.get("text", "Retweeted something"),
        "created_at": raw.get("created_at", _fake_timestamp()),
        "avatar_url": raw.get("avatar_url", None),
        "like_count": raw.get("like_count", random.randint(0, 5000)),
        "retweet_count": raw.get("retweet_count", random.randint(0, 2000)),
    }

def normalize_reply(raw):
    return {
        "type": "reply",
        "user": raw.get("user", "unknown"),
        "tweet_id": raw.get("id", _fake_id()),
        "text": raw.get("text", "This is a reply"),
        "created_at": raw.get("created_at", _fake_timestamp()),
        "avatar_url": raw.get("avatar_url", None),
        "like_count": raw.get("like_count", random.randint(0, 500)),
        "reply_count": raw.get("reply_count", random.randint(0, 200)),
    }
