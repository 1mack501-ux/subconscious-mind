import ffmpeg
import os
import uuid
import requests

class CompositionService:
    def composite_video(self, scene_urls: list, audio_path: str, output_path: str, transition: str = "fade"):
        """
        Downloads scene clips, concatenates them with transitions, and merges with original audio.
        """
        temp_dir = f"/tmp/composition_{uuid.uuid4()}"
        os.makedirs(temp_dir, exist_ok=True)
        
        local_scene_paths = []
        try:
            # 1. Download scenes
            for i, url in enumerate(scene_urls):
                local_path = os.path.join(temp_dir, f"scene_{i}.mp4")
                self._download_file(url, local_path)
                local_scene_paths.append(local_path)

            if not local_scene_paths:
                raise ValueError("No scenes to composite")

            # 2. Composition with FFmpeg
            # For simplicity and robustness, we'll start with basic concat
            # but we'll use a filter complex if transitions are requested.
            
            video_only = os.path.join(temp_dir, "video_only.mp4")
            
            if len(local_scene_paths) == 1:
                # Just one scene, no need to concat
                video_only = local_scene_paths[0]
            else:
                # Multiple scenes
                input_streams = [ffmpeg.input(p) for p in local_scene_paths]
                
                # Basic concat for now (fastest)
                # To do real transitions like xfade, we need to know durations and use complex filters.
                # Example for 2 clips with 1s fade:
                # [0:v][1:v]xfade=transition=fade:duration=1:offset=clip0_duration-1[v]
                
                concat_file = os.path.join(temp_dir, "concat.txt")
                with open(concat_file, "w") as f:
                    for path in local_scene_paths:
                        f.write(f"file '{path}'\n")
                
                (
                    ffmpeg
                    .input(concat_file, format='concat', safe=0)
                    .output(video_only, c='copy')
                    .run(overwrite_output=True, capture_stdout=True, capture_stderr=True)
                )

            # 3. Merge with audio
            (
                ffmpeg
                .input(video_only)
                .input(audio_path)
                .output(output_path, vcodec='libx264', acodec='aac', shortest=None)
                .run(overwrite_output=True, capture_stdout=True, capture_stderr=True)
            )

            return output_path

        finally:
            # Cleanup
            import shutil
            shutil.rmtree(temp_dir, ignore_errors=True)

    def _download_file(self, url: str, dest: str):
        if url.startswith("http"):
            response = requests.get(url, stream=True)
            with open(dest, "wb") as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
        else:
            # If it's already a local path (for testing)
            import shutil
            shutil.copy(url, dest)

composition_service = CompositionService()
