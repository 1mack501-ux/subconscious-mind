from fastapi import APIRouter, BackgroundTasks, HTTPException
from pydantic import BaseModel
from app.workers.video_pipeline import process_video_pipeline
import uuid

router = APIRouter()

class UploadRequest(BaseModel):
    file_url: str
    project_id: str = None

@router.post("/process")
async def trigger_pipeline(request: UploadRequest):
    project_id = request.project_id or str(uuid.uuid4())
    # In a real app, we would use .delay() to send to Celery
    # For this environment, we might want to run it synchronously or in background task for demo
    process_video_pipeline.delay(project_id, request.file_url)
    
    return {
        "message": "Pipeline started",
        "project_id": project_id
    }
