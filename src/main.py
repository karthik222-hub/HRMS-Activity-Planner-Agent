#!/usr/bin/env python3
import json
import sys
import uvicorn
from src.controller.controller import ActivityPlannerController
from src.api.app import app

def main():
    """Main entry point - can run as CLI or FastAPI server"""
    if len(sys.argv) > 1 and sys.argv[1] == "server":
        # Run FastAPI server
        uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
    else:
        # Run CLI demo
        controller = ActivityPlannerController()
        
        sample_input = {
            "event_type": "team_building",
            "target_audience": {
                "departments": ["Engineering", "HR"],
                "roles": ["attendee"]
            },
            "recommended_date": "2024-02-15",
            "recommended_duration": 240,
            "budget_estimate": 5000.00,
            "venue_suggestions": ["Conference Room A", "Outdoor Pavilion"],
            "activity_suggestions": [
                {
                    "name": "Team Building Exercise",
                    "description": "Interactive team building activities",
                    "estimated_duration_minutes": 120
                },
                {
                    "name": "Networking Lunch",
                    "description": "Casual networking over lunch",
                    "estimated_duration_minutes": 90
                }
            ],
            "expected_participation": 30
        }
        
        try:
            result_json = controller.process_request(sample_input)
            print(result_json)
            return result_json
        except Exception as e:
            error_response = {"type": "error", "message": str(e)}
            print(json.dumps(error_response, indent=2))
            return json.dumps(error_response)

if __name__ == "__main__":
    main()