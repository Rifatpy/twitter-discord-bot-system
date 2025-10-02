# backend/twitter_client.py
import os
import httpx

BEARER_TOKEN = os.getenv("TWITTER_BEARER_TOKEN")

HEADERS = {"Authorization": f"Bearer {BEARER_TOKEN}"}
BASE_URL = "https://api.twitter.com/2"

async def get_user_id(username: str):
    url = f"{BASE_URL}/users/by/username/{username}"
    async with httpx.AsyncClient() as client:
        resp = await client.get(url, headers=HEADERS)
        resp.raise_for_status()
        return resp.json()["data"]["id"]

async def get_latest_tweets(user_id: str, since_id: str = None):
    url = f"{BASE_URL}/users/{user_id}/tweets"
    params = {"tweet.fields": "created_at"}
    if since_id:
        params["since_id"] = since_id
    async with httpx.AsyncClient() as client:
        resp = await client.get(url, headers=HEADERS, params=params)
        resp.raise_for_status()
        return resp.json().get("data", [])
