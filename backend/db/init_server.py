from mongo import db

# Replace with your chosen channel
SERVER_ID = 1422106290393579540
CHANNEL_ID = 1422135139235921951  # 👈 using the "test" channel

db.servers.update_one(
    {"server_id": SERVER_ID},
    {"$set": {
        "approved": True,
        "subscriptions": ["elonmusk"],  # 👈 must match fake_events
        "limit": 5,
        "channel_id": CHANNEL_ID
    }},
    upsert=True
)

print(f"✅ Server {SERVER_ID} initialized with channel {CHANNEL_ID}")
