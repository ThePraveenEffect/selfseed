import os
from typing import Optional

import cv2
import mediapipe as mp
import numpy as np

from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision

MODEL_PATH = os.path.join(os.path.dirname(__file__), "..", "ml", "pose_landmarker.task")

_LANDMARKER: Optional["vision.PoseLandmarker"] = None
_stage: Optional[str] = None
_counter: int = 0


def _get_landmarker() -> Optional["vision.PoseLandmarker"]:
    global _LANDMARKER
    if _LANDMARKER is not None:
        return _LANDMARKER

    if not os.path.exists(MODEL_PATH):
        return None

    base_options = mp_python.BaseOptions(model_asset_path=MODEL_PATH)
    options = vision.PoseLandmarkerOptions(
        base_options=base_options,
        running_mode=vision.RunningMode.IMAGE,
        num_poses=1,
    )
    _LANDMARKER = vision.PoseLandmarker.create_from_options(options)
    return _LANDMARKER


def calculate_angle(a, b, c) -> float:
    a = np.array(a)
    b = np.array(b)
    c = np.array(c)

    radians = np.arctan2(c[1] - b[1], c[0] - b[0]) - np.arctan2(
        a[1] - b[1], a[0] - b[0]
    )
    angle = abs(radians * 180.0 / np.pi)
    if angle > 180:
        angle = 360 - angle
    return angle


def reset_counter() -> None:
    global _stage, _counter
    _stage = None
    _counter = 0


def _landmark_xy(landmarks, idx) -> tuple[float, float]:
    lm = landmarks[idx]
    return (lm.x, lm.y)


def detect_pushup(landmarks) -> tuple[int, float]:
    """Count push-up reps from elbow angle (landmarks 11=shoulder L, 13=elbow L, 15=wrist L)."""
    global _stage, _counter

    shoulder = _landmark_xy(landmarks, 11)
    elbow = _landmark_xy(landmarks, 13)
    wrist = _landmark_xy(landmarks, 15)

    angle = calculate_angle(shoulder, elbow, wrist)

    if angle < 90:
        _stage = "down"
    if angle > 160 and _stage == "down":
        _stage = "up"
        _counter += 1

    return _counter, angle


def detect_squat(landmarks) -> tuple[int, float]:
    """Count squat reps from knee angle (landmarks 23=hip L, 25=knee L, 27=ankle L)."""
    global _stage, _counter

    hip = _landmark_xy(landmarks, 23)
    knee = _landmark_xy(landmarks, 25)
    ankle = _landmark_xy(landmarks, 27)

    angle = calculate_angle(hip, knee, ankle)

    if angle > 160:
        _stage = "up"
    if angle < 100 and _stage == "up":
        _stage = "down"
        _counter += 1

    return _counter, angle


def analyze_image(image_bytes: bytes, detector) -> dict:
    """Run pose detection on raw image bytes and return a pose result dict."""
    landmarker = _get_landmarker()

    if landmarker is None:
        return {"detected": False, "count": 0, "stage": "unknown", "angle": None}

    image = cv2.imdecode(np.frombuffer(image_bytes, np.uint8), cv2.IMREAD_COLOR)
    if image is None:
        return {"detected": False, "count": 0, "stage": "unknown", "angle": None}

    rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)

    result = landmarker.detect(mp_image)

    if not result.pose_landmarks or len(result.pose_landmarks) == 0:
        return {"detected": False, "count": 0, "stage": "unknown", "angle": None}

    landmarks = result.pose_landmarks[0]
    reps, angle = detector(landmarks)

    return {
        "detected": True,
        "count": reps,
        "angle": angle,
        "stage": _stage,
    }
