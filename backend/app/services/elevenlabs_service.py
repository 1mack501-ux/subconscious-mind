import os
import requests

class ElevenLabsService:
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("ELEVENLABS_API_KEY", "mock_key")
        self.base_url = "https://api.elevenlabs.io/v1"

    def text_to_speech(self, text: str, voice_id: str = "21m00Tcm4TlvDq8ikWAM", output_path: str = None):
        """
        Generates speech from text using ElevenLabs API.
        """
        print(f"Generating speech for: {text[:50]}... with voice: {voice_id}")
        
        if self.api_key == "mock_key":
            return self._mock_tts(text, output_path)

        url = f"{self.base_url}/text-to-speech/{voice_id}"
        headers = {
            "Accept": "audio/mpeg",
            "Content-Type": "application/json",
            "xi-api-key": self.api_key
        }
        data = {
            "text": text,
            "model_id": "eleven_monolingual_v1",
            "voice_settings": {
                "stability": 0.5,
                "similarity_boost": 0.5
            }
        }

        response = requests.post(url, json=data, headers=headers)
        if response.status_code == 200:
            if output_path:
                with open(output_path, "wb") as f:
                    f.write(response.content)
                return output_path
            return response.content
        else:
            print(f"ElevenLabs error: {response.text}")
            return self._mock_tts(text, output_path)

    def _mock_tts(self, text: str, output_path: str):
        """
        Returns a mock audio file path.
        """
        if output_path:
            # In a real mock, we could copy a placeholder wav
            with open(output_path, "wb") as f:
                f.write(b"MOCK AUDIO CONTENT")
            return output_path
        return b"MOCK AUDIO CONTENT"

eleven_labs_service = ElevenLabsService()
