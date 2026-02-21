from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from app.routes.api import api_router
from app.routes.web import router as web_router

from app.config.database import engine, Base

from app.models import player_model, quiz_model

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Backend Database Map Kampus")

app.include_router(api_router, prefix="/api/v1")

app.include_router(web_router, tags=["Web View"])

@app.get("/")
def read_root():
    return {"message": "Server API jalan lancar bray!"}