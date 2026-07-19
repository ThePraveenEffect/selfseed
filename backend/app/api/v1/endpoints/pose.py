from fastapi import APIRouter, UploadFile, File

from app.services.pose_service import analyze_image, detect_pushup, detect_squat

router = APIRouter()


@router.post("/pushup")
async def pushup(file: UploadFile = File(...)):
    image_bytes = await file.read()
    return analyze_image(image_bytes, detect_pushup)


@router.post("/squat")
async def squat(file: UploadFile = File(...)):
    image_bytes = await file.read()
    return analyze_image(image_bytes, detect_squat)
