import ffmpeg
import os

class AudioService:
    def extract_audio(self, video_path: str, output_path: str):
        """
        Extracts high-quality mono audio from video for transcription.
        """
        try:
            (
                ffmpeg
                .input(video_path)
                .output(output_path, acodec='pcm_s16le', ac=1, ar='16k')
                .run(overwrite_output=True, capture_stdout=True, capture_stderr=True)
            )
            return output_path
        except ffmpeg.Error as e:
            print(f"FFmpeg error: {e.stderr.decode()}")
            raise

audio_service = AudioService()
