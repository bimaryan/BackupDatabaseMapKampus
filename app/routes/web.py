import os
from fastapi import APIRouter, Request, Depends
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from sqlalchemy import func # Import func buat ngitung Total, Average, dll

from app.config.database import get_db
from app.models.player_model import Player
from app.models.quiz_model import QuizHistory

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

# --- ROUTE DASHBOARD (BARU) ---
@router.get("/", response_class=HTMLResponse)
@router.get("/dashboard", response_class=HTMLResponse)
def halaman_dashboard(request: Request, db: Session = Depends(get_db)):
    # Ngitung statistik dari database
    total_players = db.query(func.count(Player.user_id)).scalar() or 0
    total_uang = db.query(func.sum(Player.money)).scalar() or 0
    total_kuis = db.query(func.count(QuizHistory.id)).scalar() or 0
    rata_ipk = db.query(func.avg(QuizHistory.ipk)).scalar() or 0.0
    
    # Ambil 5 player terbaru buat ditampilin di tabel ringkasan
    recent_players = db.query(Player).order_by(Player.created_at.desc()).limit(5).all()

    stats = {
        "total_players": total_players,
        "total_uang": total_uang,
        "total_kuis": total_kuis,
        "rata_ipk": round(rata_ipk, 2)
    }

    return templates.TemplateResponse("dashboard.html", {"request": request, "stats": stats, "recent_players": recent_players})

# --- ROUTE TABEL PLAYERS ---
@router.get("/tabel-players", response_class=HTMLResponse)
def tampilkan_tabel_players(request: Request, db: Session = Depends(get_db)):
    players = db.query(Player).all()
    return templates.TemplateResponse("players.html", {
        "request": request, 
        "players": players,
        "api_token": os.getenv("API_KEY_TOKEN") 
    })

# --- ROUTE TABEL KUIS ---
@router.get("/tabel-quiz", response_class=HTMLResponse)
def tampilkan_tabel_quiz(request: Request, db: Session = Depends(get_db)):
    quizzes = db.query(QuizHistory).all()
    return templates.TemplateResponse("quiz.html", {"request": request, "quizzes": quizzes, "api_token": os.getenv("API_KEY_TOKEN")})