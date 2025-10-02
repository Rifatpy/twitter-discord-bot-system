# backend/constants.py

# All event types supported by this bot
ALLOWED_EVENT_TYPES = ["tweet", "profile_update", "follow", "retweet", "reply"]

# Default filter values when creating a new server document
DEFAULT_FILTERS = {etype: True for etype in ALLOWED_EVENT_TYPES}
