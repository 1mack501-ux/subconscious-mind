import os
import uuid
import requests
from app.workers import celery_app
from app.services.s3_service import s3_service
from app.services.audio_service import audio_service
from app.services.transcription_service import transcription_service
from app.services.segmentation_service import segmentation_service
from app.services.ai_generation_service import ai_generation_service
from app.services.composition_service import composition_service

@celery_app.task(name="process_video_pipeline")
def process_video_pipeline(project_id: str, file_url: str, style: str = "cinematic"):
    """
    Refined video processing pipeline using modular services.
    """
    print(f"Starting pipeline for project {project_id}")
    
    # 1. Download source to local temp
    local_video_path = f"/tmp/{uuid.uuid4()}_{os.path.basename(file_url)}"
    _download_file(file_url, local_video_path)
    
    try:
        # 2. Extract Audio
        audio_path = f"/tmp/{uuid.uuid4()}.wav"
        audio_service.extract_audio(local_video_path, audio_path)
        
        # 3. Transcribe (faster-whisper)
        transcript = transcription_service.transcribe(audio_path)
        
        # 4. Scene Segmentation
        scenes = segmentation_service.segment_scenes(transcript)
        
        # 5. AI Scene Generation
        generated_scene_urls = []
        for scene in scenes:
            scene_url = ai_generation_service.generate_scene_video(
                prompt=scene["text"],
                duration=scene["end"] - scene["start"],
                style=style
            )
            generated_scene_urls.append(scene_url)
        
        # 6. Composition
        final_video_local_path = f"/tmp/{uuid.uuid4()}_final.mp4"
        composition_service.composite_video(
            generated_scene_urls, 
            audio_path, 
            final_video_local_path,
            transition="fade"
        )
        
        # 7. Upload to R2
        final_video_url = s3_service.upload_file(final_video_local_path)
        
        return {
            "status": "success", 
            "project_id": project_id,
            "video_url": final_video_url
        }

    finally:
        # Cleanup
        _safe_remove(local_video_path)
        if 'audio_path' in locals(): _safe_remove(audio_path)
        if 'final_video_local_path' in locals(): _safe_remove(final_video_local_path)

def _download_file(url: str, dest_path: str):
    response = requests.get(url, stream=True)
    with open(dest_path, "wb") as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)

def _safe_remove(path: str):
    try:
        if os.path.exists(path):
            os.remove(path)
    except Exception as e:
        print(f"Error removing {path}: {e}")
