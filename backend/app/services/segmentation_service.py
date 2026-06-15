class SegmentationService:
    def segment_scenes(self, transcript: dict, pause_threshold: float = 2.0):
        """
        Segments transcript into scenes based on pauses and text length.
        """
        scenes = []
        current_scene_text = []
        scene_start = None
        last_end = 0.0

        for segment in transcript.get("segments", []):
            start = segment["start"]
            end = segment["end"]
            text = segment["text"].strip()

            if scene_start is None:
                scene_start = start

            # Check for significant pause
            if start - last_end > pause_threshold and current_scene_text:
                scenes.append({
                    "start": scene_start,
                    "end": last_end,
                    "text": " ".join(current_scene_text)
                })
                current_scene_text = []
                scene_start = start

            current_scene_text.append(text)
            last_end = end

        # Add the last scene
        if current_scene_text:
            scenes.append({
                "start": scene_start,
                "end": last_end,
                "text": " ".join(current_scene_text)
            })

        return scenes

segmentation_service = SegmentationService()
