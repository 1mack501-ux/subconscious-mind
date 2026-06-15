import os
import sys
import unittest
from unittest.mock import MagicMock, patch

# Add the app directory to sys.path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from app.workers.video_pipeline import extract_audio, segment_scenes

class TestVideoPipeline(unittest.TestCase):
    def test_segment_scenes(self):
        transcript = {
            "segments": [
                {"text": "Hello world", "start": 0.0, "end": 2.0},
                {"text": "This is a test", "start": 5.0, "end": 8.0}
            ]
        }
        scenes = segment_scenes(transcript)
        print(f"DEBUG: scenes = {scenes}")
        self.assertEqual(len(scenes), 2)
        self.assertEqual(scenes[0]["text"], "Hello world")
        self.assertEqual(scenes[1]["text"], "This is a test")

    @patch('ffmpeg.run')
    @patch('ffmpeg.input')
    def test_extract_audio(self, mock_input, mock_run):
        # Mocking ffmpeg calls
        mock_input.return_value.output.return_value.run.return_value = None
        
        extract_audio("input.mp4", "output.wav")
        mock_input.assert_called_with("input.mp4")

if __name__ == '__main__':
    unittest.main()
