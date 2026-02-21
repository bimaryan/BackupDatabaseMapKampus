from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class QuizBase(BaseModel):
    score: int = 0
    ipk: float = 0.0
    prodi: Optional[str] = None

class QuizCreate(QuizBase):
    user_id: int

class QuizResponse(QuizCreate):
    id: int
    last_played: datetime

    class Config:
        from_attributes = True

class QuizUpdate(BaseModel):
    score: Optional[int] = None
    ipk: Optional[float] = None
    prodi: Optional[str] = None