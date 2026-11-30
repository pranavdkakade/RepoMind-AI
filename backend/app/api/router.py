from fastapi import APIRouter
from app.api.v1 import analyze, snapshots, chat

api_router = APIRouter()

api_router.include_router(analyze.router, prefix="/analyze", tags=["Analysis"])
api_router.include_router(snapshots.router, prefix="/snapshots", tags=["Snapshots"])
api_router.include_router(chat.router, prefix="/chat", tags=["Chat"])
