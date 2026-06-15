from faster_whisper import WhisperModel
import os

class TranscriptionService:
    def __init__(self, model_size="base", device="cpu", compute_type="int8"):
        self.model = WhisperModel(model_size, device=device, compute_type=compute_type)

    def transcribe(self, audio_path: str):
        """
        Transcribes audio and returns segments with word-level timestamps.
        """
        segments, info = self.model.transcribe(audio_path, beam_size=5, word_timestamps=True)
        
        results = []
        for segment in segments:
            results.append({
                "start": segment.start,
                "end": segment.end,
                "text": segment.text,
                "words": [
                    {"word": word.word, "start": word.start, "end": word.end}
                    for word in segment.words
                ] if segment.words else []
            })
            
        return {
            "language": info.language,
            "language_probability": info.language_probability,
            "segments": results
        }

# Default instance
transcription_service = TranscriptionService()
