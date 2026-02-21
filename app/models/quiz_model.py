from sqlalchemy import Column, BigInteger, Integer, Float, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from app.config.database import Base

class QuizHistory(Base):
    __tablename__ = "quiz_history"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey("players.user_id", ondelete="CASCADE"))
    score = Column(Integer, default=0)
    ipk = Column(Float, default=0.0)
    last_played = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    prodi = Column(String)

    # Relasi balik
    player = relationship("Player", back_populates="quiz_histories")