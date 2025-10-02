from pydantic import BaseModel
from typing import List

class ServerConfig(BaseModel):
    server_id: int
    channel_id: int
    subscriptions: List[str]  # list of twitter handles
    enabled_event_types: List[str]  # ["tweet", "follow", "profile_update"]
