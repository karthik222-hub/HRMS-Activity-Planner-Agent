import json
from pydantic import BaseModel, ValidationError
from typing import Dict, Any

class EventRecommendation(BaseModel):
    event_type: str
    target_audience: Dict[str, Any]
    recommended_date: str
    recommended_duration: int
    budget_estimate: float
    venue_suggestions: list
    activity_suggestions: list
    expected_participation: int
    reference_event_id: int = None

def validate_recommendation_json(data: Dict) -> bool:
    """Validate recommendation JSON against schema"""
    try:
        EventRecommendation(**data)
        return True
    except ValidationError as e:
        print(f"Validation error: {e}")
        return False

def sanitize_json_output(text: str) -> Dict:
    """Extract and sanitize JSON from text response"""
    try:
        # Find JSON in text
        start = text.find('{')
        end = text.rfind('}') + 1
        if start != -1 and end != 0:
            json_str = text[start:end]
            return json.loads(json_str)
    except:
        pass
    return {}