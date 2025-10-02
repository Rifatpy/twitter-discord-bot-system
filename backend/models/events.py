from pydantic import BaseModel
from typing import Optional

class MiniTweet(BaseModel):
    id: str
    text: str
    user: str
    created_at: str

class ProfileUpdate(BaseModel):
    user: str
    old_bio: Optional[str]
    new_bio: Optional[str]

class FollowEvent(BaseModel):
    follower: str
    followed: str
