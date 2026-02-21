from pydantic import BaseModel
from typing import List, Optional, Any
from datetime import datetime

class PlayerBase(BaseModel):
    money: int = 0
    inventory: list = []
    cars: list = []
    last_daily_claim: int = 0
    daily_streak: int = 0

class PlayerCreate(PlayerBase):
    user_id: int

class PlayerResponse(PlayerCreate):
    created_at: datetime
    
    class Config:
        from_attributes = True

class PlayerUpdate(BaseModel):
    money: Optional[int] = None
    inventory: Optional[list] = None
    cars: Optional[list] = None
    last_daily_claim: Optional[int] = None
    daily_streak: Optional[int] = None