from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.models.player_model import Player
from app.views.player_view import PlayerCreate, PlayerResponse, PlayerUpdate

router = APIRouter()

@router.post("/", response_model=PlayerResponse)
def create_player(player: PlayerCreate, db: Session = Depends(get_db)):
    db_player = db.query(Player).filter(Player.user_id == player.user_id).first()
    if db_player:
        raise HTTPException(status_code=400, detail="User ID udah terdaftar bray!")
    
    new_player = Player(**player.model_dump())
    db.add(new_player)
    db.commit()
    db.refresh(new_player)
    return new_player

@router.get("/{user_id}", response_model=PlayerResponse)
def get_player(user_id: int, db: Session = Depends(get_db)):
    player = db.query(Player).filter(Player.user_id == user_id).first()
    if not player:
        raise HTTPException(status_code=404, detail="Player gak ketemu")
    return player

@router.put("/{user_id}", response_model=PlayerResponse)
def update_player(user_id: int, player_update: PlayerUpdate, db: Session = Depends(get_db)):
    db_player = db.query(Player).filter(Player.user_id == user_id).first()
    if not db_player:
        raise HTTPException(status_code=404, detail="Player gak ketemu bray!")

    update_data = player_update.model_dump(exclude_unset=True)
    
    for key, value in update_data.items():
        setattr(db_player, key, value)
    
    db.commit()
    db.refresh(db_player)
    return db_player

@router.delete("/{user_id}")
def delete_player(user_id: int, db: Session = Depends(get_db)):
    db_player = db.query(Player).filter(Player.user_id == user_id).first()
    if not db_player:
        raise HTTPException(status_code=404, detail="Player gak ketemu bray!")
    
    db.delete(db_player)
    db.commit()
    return {"message": f"Data player dengan ID {user_id} berhasil dihapus permanen!"}