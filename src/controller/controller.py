import json
from typing import Dict, List, Any
from src.blackboard.blackboard import Blackboard
from src.knowledge_sources.event_recommender import EventRecommender

class ActivityPlannerController:
    def __init__(self):
        self.blackboard = Blackboard()
        self.event_recommender = EventRecommender(self.blackboard)

    def process_request(self, input_data: Dict) -> str:
        """Main entry point - returns JSON string for database insertion"""
        
        # Validate input constraints
        if input_data.get("recommended_duration", 0) > 480:  # 8 hours max
            input_data["recommended_duration"] = 480
            
        if input_data.get("budget_estimate", 0) <= 0:
            input_data["budget_estimate"] = 1000  # Default budget
            
        # Generate recommendation
        recommendation = self.event_recommender.generate_recommendation(input_data)
        
        # Validate output format
        payload = recommendation["payload"]
        
        # Ensure required fields
        required_fields = ["event_type", "target_audience", "recommended_date", 
                          "recommended_duration", "budget_estimate", "venue_suggestions",
                          "activity_suggestions", "expected_participation"]
        
        for field in required_fields:
            if field not in payload:
                raise ValueError(f"Missing required field: {field}")
        
        return json.dumps(recommendation, default=str, indent=2)

    def validate_and_insert(self, recommendation_json: str) -> int:
        """Validate and insert recommendation into database"""
        data = json.loads(recommendation_json)
        
        if data["type"] != "event_recommendation":
            raise ValueError("Invalid recommendation type")
            
        return self.blackboard.insert_recommendation(data["payload"])