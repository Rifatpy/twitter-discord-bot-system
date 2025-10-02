import asyncio
import json
import websockets

async def listen():
    url = "wss://example-twitter-stream"  # placeholder
    async with websockets.connect(url) as ws:
        async for message in ws:
            event = json.loads(message)
            print("🔹 Raw event:", event)
            # TODO: save to Mongo, route to EventRouter

if __name__ == "__main__":
    asyncio.run(listen())
