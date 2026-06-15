import unittest
from unittest.mock import MagicMock, patch
import os
import sys

# Add the app directory to sys.path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from app.services.audio_service import audio_service
from app.services.segmentation_service import segmentation_service
from app.services.ai_generation_service import ai_generation_service

class TestServices(unittest.TestCase):
    @patch('ffmpeg.run')
    @patch('ffmpeg.input')
    def test_audio_extraction(self, mock_input, mock_run):
        mock_input.return_value.output.return_value.run.return_value = (None, None)
        path = audio_service.extract_audio("input.mp4", "output.wav")
        self.assertEqual(path, "output.wav")
        mock_input.assert_called_with("input.mp4")

    def test_segmentation(self):
        transcript = {
            "segments": [
                {"start": 0.0, "end": 2.0, "text": "Hello"},
                {"start": 5.0, "end": 7.0, "text": "World"}
            ]
        }
        scenes = segmentation_service.segment_scenes(transcript, pause_threshold=2.0)
        self.assertEqual(len(scenes), 2)
        self.assertEqual(scenes[0]["text"], "Hello")
        self.assertEqual(scenes[1]["text"], "World")

    def test_ai_generation_stub(self):
        url = ai_generation_service.generate_scene_video("test prompt", 5.0)
        self.assertTrue(url.startswith("http"))

if __name__ == '__main__':
    unittest.main()
