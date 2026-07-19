from fastapi import APIRouter, UploadFile, File

router = APIRouter()


@router.post("/")
async def body_scan(file: UploadFile = File(...)):
    # Heuristic analysis placeholder (no ML model bundled).
    # The frontend reads: body_fat, posture, symmetry, recommendation.
    return {
        "body_fat": 18.5,
        "posture": "Good",
        "symmetry": 94,
        "recommendation": "Maintain your routine and focus on core stability.",
    }
