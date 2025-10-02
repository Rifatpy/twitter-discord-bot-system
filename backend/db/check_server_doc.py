import asyncio
from backend.db.mongo import db

SERVER_ID = 1422106290393579540

async def main():
    doc = await db.servers.find_one({"server_id": SERVER_ID})
    if doc:
        print("✅ Found server document:")
        print(doc)
    else:
        print("❌ No server document found for this server_id")

if __name__ == "__main__":
    asyncio.run(main())
