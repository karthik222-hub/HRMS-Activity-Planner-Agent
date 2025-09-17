from fastapi import APIRouter, HTTPException
from src.controller.controller import ActivityPlannerController
from src.api.app import ActivityRequest
from src.logger import logger
import json

router = APIRouter(prefix="/recommendations", tags=["recommendations"])
controller = ActivityPlannerController()

@router.post("/")
async def create_recommendation(request: ActivityRequest):
    try:
        result = controller.process_request(request.dict())
        return {"status": "success", "data": json.loads(result)}
    except Exception as e:
        logger.error(f"Recommendation error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/")
async def list_recommendations():
    return {"recommendations": []}