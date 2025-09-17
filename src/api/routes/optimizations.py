from fastapi import APIRouter, HTTPException
from src.knowledge_sources.cost_optimizer import CostOptimizer
from src.blackboard.blackboard import Blackboard
from src.api.app import OptimizationRequest
from src.logger import logger

router = APIRouter(prefix="/optimizations", tags=["optimizations"])
blackboard = Blackboard()
optimizer = CostOptimizer(blackboard)

@router.post("/")
async def create_optimization(request: OptimizationRequest):
    try:
        result = optimizer.generate_optimization(request.event_id)
        return {"status": "success", "data": result}
    except Exception as e:
        logger.error(f"Optimization error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{event_id}")
async def get_optimizations(event_id: int):
    return {"optimizations": []}