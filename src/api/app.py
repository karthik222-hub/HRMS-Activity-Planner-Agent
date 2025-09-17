from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, List, Optional
from src.controller.controller import ActivityPlannerController
from src.logger import logger
import json

app = FastAPI(title="Activity Planner Agent", version="1.0.0")
controller = ActivityPlannerController()

class ActivityRequest(BaseModel):
    event_type: str
    recommended_date: str
    expected_participation: int

class OptimizationRequest(BaseModel):
    event_id: str

@app.get("/")
async def root():
    return {"message": "Activity Planner Agent API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "activity-planner-agent"}

@app.post("/recommendations")
async def create_recommendation(request: ActivityRequest):
    try:
        result_json = controller.process_request(request.dict())
        result_data = json.loads(result_json)
        
        # Insert into database
        recommendation_id = controller.validate_and_insert(result_json)
        result_data["recommendation_id"] = recommendation_id
        
        return {"status": "success", "data": result_data}
    except Exception as e:
        logger.error(f"API error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/optimizations")
async def create_optimization(request: OptimizationRequest):
    try:
        from src.knowledge_sources.cost_optimizer import CostOptimizer
        from src.blackboard.blackboard import Blackboard
        
        blackboard = Blackboard()
        optimizer = CostOptimizer(blackboard)
        result = optimizer.generate_optimization(request.event_id)
        
        if "error" in result:
            raise HTTPException(status_code=404, detail=result["error"])
        
        # Insert optimization into database
        optimization_id = blackboard.insert_optimization(result)
        result["optimization_id"] = optimization_id
            
        return {"status": "success", "data": result}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Optimization error: {e}")
        raise HTTPException(status_code=500, detail=str(e))