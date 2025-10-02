🚀 Twitter Monitor Discord Bot

A Discord bot that monitors Twitter accounts in real time and sends updates (Tweets, Retweets, Replies, Profile updates, Follows) into your Discord server.
Includes both Subscriber Bot (for servers) and Admin Bot (for global management).

📦 Features

🐦 Track multiple Twitter accounts.

🔔 Event types supported:

New Tweet

Retweet

Reply

Follow

Profile update

⚙️ Admin approval system (/approve_server, /suspend_server).

🎛️ Per-server subscription management (!subscribe, !monitor).

🎯 Event filtering (!filter tweet,reply).

📊 Global stats (/global_status).

💾 MongoDB persistence.

✅ Environment-based configuration (.env).

⚙️ Setup
1. Clone Repo
git clone <repo-url>
cd Twitter-Monitor-Discord-Bot

2. Create Virtual Environment
python -m venv .venv
# Activate it:
# Linux/macOS:
source .venv/bin/activate
# Windows:
.venv\Scripts\activate

3. Install Dependencies
pip install -r requirements.txt

4. Configure Environment

Copy .env.example → .env and fill in values:

SUBSCRIBER_BOT_TOKEN=your_subscriber_token_here
ADMIN_BOT_TOKEN=your_admin_token_here
MONGO_URI=mongodb://localhost:27017
MONGO_DB=twitter_monitor

▶️ Running the Bots
Subscriber Bot (server-facing)
python -m discord_bot.subscriber_bot

Admin Bot (admin-facing)
python -m discord_bot.admin_bot

💬 Commands
Subscriber Bot (!)
Command	Description
!approve	Approve the server (admin-controlled).
!subscribe <username>	Subscribe to a Twitter account.
!monitor	List monitored accounts.
!filter tweet,reply	Set which events to receive.
!reset	Reset server subscriptions.
!status	Show current server status.
!setchannel	Set output channel for events.
!clear	Clear all settings.
!help	Show help embed.
Admin Bot (/ slash commands)
Command	Description
/approve_server <id>	Approve a server to receive events.
/suspend_server <id>	Suspend a server.
/set_limit <id> <limit>	Limit max subscriptions for a server.
/global_status	Show global stats (servers, subs).
🧪 Testing

Use the included script to generate fake events:

python backend/fake_events.py


This will insert mock events into MongoDB and send them through the pipeline.

📊 Tech Stack

discord.py 2.4

Motor
 (async MongoDB driver)

python-dotenv

httpx

🐳 Docker (optional)

Build:

docker build -t twitter-bot .


Run:

docker run --env-file .env twitter-bot

📜 License

MIT (or your preferred license).