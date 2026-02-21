from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.config.database import get_db
from app.models.quiz_model import QuizHistory
from app.models.player_model import Player
from app.views.quiz_view import QuizCreate, QuizResponse, QuizUpdate

router = APIRouter()

@router.post("/", response_model=QuizResponse)
def create_quiz_history(quiz: QuizCreate, db: Session = Depends(get_db)):
    player = db.query(Player).filter(Player.user_id == quiz.user_id).first()
    if not player:
        raise HTTPException(status_code=404, detail="Player gak ketemu bray! Bikin data player dulu.")

    new_quiz = QuizHistory(**quiz.model_dump())
    db.add(new_quiz)
    db.commit()
    db.refresh(new_quiz)
    return new_quiz

@router.get("/{user_id}", response_model=List[QuizResponse])
def get_user_quiz_history(user_id: int, db: Session = Depends(get_db)):
    quizzes = db.query(QuizHistory).filter(QuizHistory.user_id == user_id).all()
    
    return quizzes

@router.put("/{quiz_id}", response_model=QuizResponse)
def update_quiz_history(quiz_id: int, quiz_update: QuizUpdate, db: Session = Depends(get_db)):
    db_quiz = db.query(QuizHistory).filter(QuizHistory.id == quiz_id).first()
    if not db_quiz:
        raise HTTPException(status_code=404, detail="Data kuis gak ketemu bray!")
    
    update_data = quiz_update.model_dump(exclude_unset=True)
    
    for key, value in update_data.items():
        setattr(db_quiz, key, value)
    
    db.commit()
    db.refresh(db_quiz)
    return db_quiz

@router.delete("/{quiz_id}")
def delete_quiz_history(quiz_id: int, db: Session = Depends(get_db)):
    db_quiz = db.query(QuizHistory).filter(QuizHistory.id == quiz_id).first()
    if not db_quiz:
        raise HTTPException(status_code=404, detail="Data kuis gak ketemu bray!")
    
    db.delete(db_quiz)
    db.commit()
    return {"message": f"Riwayat kuis dengan ID {quiz_id} berhasil dihapus permanen!"}