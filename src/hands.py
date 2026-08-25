"""Hand landmark detection via MediaPipe Tasks API."""

from pathlib import Path

import cv2
import mediapipe as mp
from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision

MODEL_PATH = Path(__file__).parent.parent / "hand_landmarker.task"

_landmarker = None


def get_landmarker(num_hands: int = 1):
    global _landmarker
    if _landmarker is None:
        base = mp_python.BaseOptions(model_asset_path=str(MODEL_PATH))
        options = vision.HandLandmarkerOptions(
            base_options=base,
            running_mode=vision.RunningMode.VIDEO,
            num_hands=num_hands,
        )
        _landmarker = vision.HandLandmarker.create_from_options(options)
    return _landmarker


def detect_frame(bgr_frame, timestamp_ms: int):
    """Returns list of 21-landmark lists (normalized coords) or []."""
    rgb = cv2.cvtColor(bgr_frame, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
    result = get_landmarker().detect_for_video(mp_image, timestamp_ms)
    return [[(lm.x, lm.y, lm.z) for lm in hand] for hand in result.hand_landmarks]
