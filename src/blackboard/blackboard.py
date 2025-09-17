import psycopg2
import json
from typing import Dict, List, Any, Optional
from src.config import POSTGRES_URL, DEV_MODE
from src.logger import logger

class Blackboard:
    def __init__(self):
        self.conn = None
        try:
            self.conn = psycopg2.connect(POSTGRES_URL)
            self.conn.autocommit = True
            logger.info("Connected to PostgreSQL database")
        except Exception as e:
            logger.error(f"Database connection failed: {e}")
            if DEV_MODE:
                logger.info("Running in development mode with mock data")
                self.conn = None
            else:
                raise Exception(f"Database connection required but failed: {e}")

    def get_historical_events(self) -> List[Dict]:
        if not self.conn:
            # Mock data for development
            return [
                {
                    "id": 1,
                    "event_type": "team_building",
                    "date": "2024-01-15",
                    "duration_minutes": 240,
                    "budget": 5000.00,
                    "venue": "Conference Room A",
                    "activities": [{"name": "Escape Room", "description": "Team puzzle", "estimated_duration_minutes": 120}],
                    "expected_participation": 25
                }
            ]
        
        with self.conn.cursor() as cur:
            cur.execute("SELECT * FROM events ORDER BY date DESC")
            columns = [desc[0] for desc in cur.description]
            return [dict(zip(columns, row)) for row in cur.fetchall()]

    def get_employees_by_departments(self, departments: List[str]) -> List[Dict]:
        if not self.conn:
            # Mock data for development
            return [
                {"id": 1, "name": "John Doe", "department": "Engineering", "role": "Developer"},
                {"id": 2, "name": "Jane Smith", "department": "HR", "role": "Manager"}
            ]
        
        with self.conn.cursor() as cur:
            cur.execute("SELECT * FROM employees WHERE department = ANY(%s)", (departments,))
            columns = [desc[0] for desc in cur.description]
            return [dict(zip(columns, row)) for row in cur.fetchall()]

    def compute_similarity(self, input_event: Dict, historical_event: Dict) -> float:
        score = 0.0
        
        # Type similarity (30%)
        if input_event.get("event_type") == historical_event.get("event_type"):
            score += 0.3
            
        # Budget similarity (25%)
        input_budget = float(input_event.get("budget_estimate", 0))
        hist_budget = float(historical_event.get("budget", 0))
        if input_budget > 0 and hist_budget > 0:
            budget_diff = abs(input_budget - hist_budget) / max(input_budget, hist_budget)
            score += 0.25 * (1 - min(budget_diff, 1))
            
        # Participation similarity (25%)
        input_part = input_event.get("expected_participation", 0)
        hist_part = historical_event.get("expected_participation", 0)
        if input_part > 0 and hist_part > 0:
            part_diff = abs(input_part - hist_part) / max(input_part, hist_part)
            score += 0.25 * (1 - min(part_diff, 1))
            
        # Activities similarity (20%)
        input_activities = set(act.get("name", "") for act in input_event.get("activity_suggestions", []))
        hist_activities = set(act.get("name", "") for act in historical_event.get("activities", []))
        if input_activities and hist_activities:
            overlap = len(input_activities & hist_activities)
            total = len(input_activities | hist_activities)
            score += 0.2 * (overlap / total if total > 0 else 0)
            
        return score

    def insert_recommendation(self, recommendation: Dict) -> int:
        if not self.conn:
            # Mock insert for development
            logger.info(f"Mock insert: {recommendation}")
            return 999  # Mock ID
        
        with self.conn.cursor() as cur:
            cur.execute("""
                INSERT INTO event_recommendations 
                (event_type, target_audience, recommended_date, recommended_duration, 
                 budget_estimate, venue_suggestions, activity_suggestions, 
                 expected_participation, reference_event_id)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s) RETURNING id
            """, (
                recommendation["event_type"],
                json.dumps(recommendation["target_audience"]),
                recommendation["recommended_date"],
                recommendation["recommended_duration"],
                recommendation["budget_estimate"],
                json.dumps(recommendation["venue_suggestions"]),
                json.dumps(recommendation["activity_suggestions"]),
                recommendation["expected_participation"],
                recommendation.get("reference_event_id")
            ))
            return cur.fetchone()[0]
    
    def get_recommendation_by_id(self, rec_id) -> Dict:
        if not self.conn:
            # Mock data for development
            return {
                "id": rec_id,
                "event_type": "team_building",
                "target_audience": {"departments": ["Engineering", "HR"], "roles": ["attendee"]},
                "recommended_date": "2024-03-15",
                "recommended_duration": 225,
                "budget_estimate": 3150.0,
                "venue_suggestions": ["Conference Room A", "Meeting Hall"],
                "activity_suggestions": [
                    {"name": "Icebreaker Games", "description": "Fun team introduction activities", "estimated_duration_minutes": 45},
                    {"name": "Problem Solving Challenge", "description": "Collaborative puzzle solving", "estimated_duration_minutes": 90},
                    {"name": "Team Lunch", "description": "Casual team meal", "estimated_duration_minutes": 60}
                ],
                "expected_participation": 30,
                "reference_event_id": 1
            }
        
        with self.conn.cursor() as cur:
            cur.execute("SELECT * FROM event_recommendations WHERE id = %s", (rec_id,))
            columns = [desc[0] for desc in cur.description]
            result = cur.fetchone()
            if result:
                row_dict = dict(zip(columns, result))
                # Parse JSON fields
                if 'target_audience' in row_dict and row_dict['target_audience']:
                    if isinstance(row_dict['target_audience'], str):
                        row_dict['target_audience'] = json.loads(row_dict['target_audience'])
                if 'venue_suggestions' in row_dict and row_dict['venue_suggestions']:
                    if isinstance(row_dict['venue_suggestions'], str):
                        row_dict['venue_suggestions'] = json.loads(row_dict['venue_suggestions'])
                if 'activity_suggestions' in row_dict and row_dict['activity_suggestions']:
                    if isinstance(row_dict['activity_suggestions'], str):
                        row_dict['activity_suggestions'] = json.loads(row_dict['activity_suggestions'])
                
                # Convert Decimal to float for JSON serialization
                for key, value in row_dict.items():
                    if hasattr(value, '__class__') and 'Decimal' in str(value.__class__):
                        row_dict[key] = float(value)
                        
                return row_dict
            return None
    
    def insert_optimization(self, optimization: Dict) -> int:
        if not self.conn:
            logger.info(f"Mock optimization insert: {optimization}")
            return 888  # Mock ID
        
        payload = optimization["payload"]
        with self.conn.cursor() as cur:
            cur.execute("""
                INSERT INTO event_optimizations 
                (optimization_type, current_metrics, optimization_suggestions, 
                 potential_impact, implementation_effort)
                VALUES (%s, %s, %s, %s, %s) RETURNING id
            """, (
                payload["optimization_type"],
                json.dumps(payload["current_metrics"]),
                json.dumps(payload["optimization_suggestions"]),
                json.dumps(payload["potential_impact"]),
                payload["implementation_effort"]
            ))
            return cur.fetchone()[0]