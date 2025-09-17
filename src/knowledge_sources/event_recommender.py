from typing import Dict, List, Any
from datetime import datetime, timedelta
import json

class EventRecommender:
    def __init__(self, blackboard):
        self.blackboard = blackboard

    def generate_recommendation(self, input_data: Dict) -> Dict:
        historical_events = self.blackboard.get_historical_events()
        
        # Find most similar event
        best_match = None
        best_score = 0
        
        for event in historical_events:
            score = self.blackboard.compute_similarity(input_data, event)
            if score > best_score:
                best_score = score
                best_match = event

        # Generate non-duplicate recommendation
        recommendation = self._mutate_event(input_data, best_match)
        
        return {
            "type": "event_recommendation",
            "payload": recommendation
        }

    def _mutate_event(self, input_data: Dict, reference_event: Dict) -> Dict:
        # Generate complete plan from minimal input
        event_type = input_data.get("event_type", "team_building")
        participation = input_data.get("expected_participation", 25)
        
        # Auto-generate based on event type and participation
        activities = self._generate_activities(event_type, participation)
        venues = self._generate_venues(participation)
        budget = self._estimate_budget(activities, participation)
        duration = self._calculate_duration(activities)
        
        rec = {
            "event_type": event_type,
            "target_audience": self._determine_audience(event_type),
            "recommended_date": input_data.get("recommended_date", (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d")),
            "recommended_duration": min(duration, 480),  # Max 8 hours
            "budget_estimate": budget,
            "venue_suggestions": venues,
            "activity_suggestions": activities,
            "expected_participation": participation,
            "reference_event_id": reference_event["id"] if reference_event else None
        }

        # Ensure no exact duplicate by mutating at least one field if too similar
        if reference_event and self._is_identical(rec, reference_event):
            # Mutate date and one activity
            rec["recommended_date"] = (datetime.strptime(rec["recommended_date"], "%Y-%m-%d") + timedelta(days=7)).strftime("%Y-%m-%d")
            if rec["activity_suggestions"]:
                rec["activity_suggestions"][0]["name"] = "Modified " + rec["activity_suggestions"][0]["name"]

        return rec
    
    def _generate_activities(self, event_type: str, participation: int) -> List[Dict]:
        """Generate activities based on event type and participation"""
        activity_templates = {
            "team_building": [
                {"name": "Icebreaker Games", "description": "Fun team introduction activities", "estimated_duration_minutes": 45},
                {"name": "Problem Solving Challenge", "description": "Collaborative puzzle solving", "estimated_duration_minutes": 90},
                {"name": "Team Lunch", "description": "Casual team meal", "estimated_duration_minutes": 60}
            ],
            "training": [
                {"name": "Skills Workshop", "description": "Professional development session", "estimated_duration_minutes": 180},
                {"name": "Q&A Session", "description": "Interactive discussion", "estimated_duration_minutes": 45},
                {"name": "Networking Break", "description": "Coffee and networking", "estimated_duration_minutes": 30}
            ],
            "meeting": [
                {"name": "Presentation", "description": "Main topic presentation", "estimated_duration_minutes": 60},
                {"name": "Discussion", "description": "Group discussion", "estimated_duration_minutes": 45},
                {"name": "Action Planning", "description": "Next steps planning", "estimated_duration_minutes": 30}
            ]
        }
        return activity_templates.get(event_type, activity_templates["team_building"])
    
    def _generate_venues(self, participation: int) -> List[str]:
        """Generate venue suggestions based on participation size"""
        if participation > 50:
            return ["Main Auditorium", "Convention Center"]
        elif participation > 20:
            return ["Conference Room A", "Meeting Hall"]
        else:
            return ["Small Conference Room", "Breakout Room"]
    
    def _estimate_budget(self, activities: List[Dict], participation: int) -> float:
        """Estimate budget based on activities and participation"""
        base_cost = float(participation * 75)  # $75 per person
        activity_cost = float(len(activities) * 300)  # $300 per activity
        return base_cost + activity_cost
    
    def _calculate_duration(self, activities: List[Dict]) -> int:
        """Calculate total duration from activities"""
        total = sum(act.get("estimated_duration_minutes", 60) for act in activities)
        return total + 30  # Add 30min buffer
    
    def _determine_audience(self, event_type: str) -> Dict:
        """Determine target audience based on event type"""
        audience_map = {
            "team_building": {"departments": ["Engineering", "HR"], "roles": ["attendee"]},
            "training": {"departments": ["Engineering", "Marketing"], "roles": ["attendee", "trainee"]},
            "meeting": {"departments": ["Management", "Engineering"], "roles": ["attendee", "presenter"]}
        }
        return audience_map.get(event_type, audience_map["team_building"])

    def _is_identical(self, rec: Dict, ref_event: Dict) -> bool:
        return (rec["event_type"] == ref_event.get("event_type") and
                rec["recommended_date"] == str(ref_event.get("date")) and
                abs(rec["budget_estimate"] - float(ref_event.get("budget", 0))) < rec["budget_estimate"] * 0.1)