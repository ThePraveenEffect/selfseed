from fastapi import APIRouter, UploadFile, File
import cv2
import numpy as np

router = APIRouter()

@router.post("/pose/pushup")
async def pushup(file: UploadFile = File(...)):

    image_bytes = await file.read()

    image = cv2.imdecode(
        np.frombuffer(image_bytes, np.uint8),
        cv2.IMREAD_COLOR,
    )

    rgb = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2RGB,
    )

    results = pose.process(rgb)

    if not results.pose_landmarks:
        return {
            "detected": False
        }

    landmarks = results.pose_landmarks.landmark

    reps, angle = detect_pushup(
        landmarks
    )

    return {
        "detected": True,
        "count": reps,
        "angle": angle,
        "stage": stage,
    }