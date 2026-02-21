from sqlalchemy import Column, BigInteger, Integer, JSON, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from app.config.database import Base

class Player(Base):
    __tablename__ = "players"
    
    user_id = Column(BigInteger, primary_key=True, index=True)
    money = Column(BigInteger, default=0)
    inventory = Column(JSON, default=list)
    cars = Column(JSON, default=list)
    last_daily_claim = Column(BigInteger, default=0)
    daily_streak = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    # Relasi
    quiz_histories = relationship("QuizHistory", back_populates="player")