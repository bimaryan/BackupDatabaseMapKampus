from fastapi import APIRouter, Depends
from app.controllers import player_controller, quiz_controller
from app.config.security import get_api_key # Import keamanan bray

api_router = APIRouter()

# Tambahkan dependencies=[Depends(get_api_key)] di level include_router
api_router.include_router(
    player_controller.router, 
    prefix="/players", 
    tags=["Players"],
    dependencies=[Depends(get_api_key)] # Kunci folder player
)

api_router.include_router(
    quiz_controller.router, 
    prefix="/quiz", 
    tags=["Quiz"],
    dependencies=[Depends(get_api_key)] # Kunci folder quiz
)