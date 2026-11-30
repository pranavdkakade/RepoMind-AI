from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel, HttpUrl
from typing import Optional
import uuid

router = APIRouter()

class AnalyzeRequest(BaseModel):
    repo_url: str
    branch: Optional[str] = "main"

class AnalyzeResponse(BaseModel):
    snapshot_id: str
    status: str
    message: str

@router.post("/", response_model=AnalyzeResponse)
async def trigger_analysis(request: AnalyzeRequest, background_tasks: BackgroundTasks):
    snapshot_id = str(uuid.uuid4())
    # Pipeline invocation will run in background worker or task runner
    return AnalyzeResponse(
        snapshot_id=snapshot_id,
        status="queued",
        message="Repository analysis has been successfully queued."
    )
