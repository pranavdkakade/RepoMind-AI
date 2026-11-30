from fastapi import APIRouter
from pydantic import BaseModel
from typing import List, Optional

router = APIRouter()

class ChatRequest(BaseModel):
    snapshot_id: str
    message: str

class Citation(BaseModel):
    file_path: str
    start_line: int
    end_line: int
    confidence: str

class ChatResponse(BaseModel):
    answer: str
    citations: List[Citation]
    confidence_badge: str

@router.post("/", response_model=ChatResponse)
async def ask_question(request: ChatRequest):
    return ChatResponse(
        answer="Grounded answer will be generated here.",
        citations=[],
        confidence_badge="Extracted"
    )
