"""YOLO object-detection adapter placeholder."""
class YoloDetector:
    def __init__(self, model_path: str | None = None) -> None:
        self.model_path = model_path

    def detect(self, frame):
        """Return detections for a frame.

        TODO: Load the validated YOLO model and return a documented list of
        detections (class, confidence, bounding box). No model is bundled.
        """
        raise NotImplementedError("Connect the YOLO model/runtime used by your build.")
