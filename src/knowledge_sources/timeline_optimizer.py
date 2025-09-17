from datetime import datetime, timedelta

class TimelineOptimizer:
    def __init__(self, blackboard):
        self.blackboard = blackboard
        
    def suggest_optimal_date(self, preferred_date: str, event_type: str):
        """Suggest optimal date avoiding conflicts"""
        base_date = datetime.strptime(preferred_date, "%Y-%m-%d")
        
        # Simple logic: if weekend, move to next weekday
        if base_date.weekday() >= 5:  # Saturday or Sunday
            days_to_add = 7 - base_date.weekday() + 1  # Next Monday
            optimal_date = base_date + timedelta(days=days_to_add)
        else:
            optimal_date = base_date
            
        return optimal_date.strftime("%Y-%m-%d")
        
    def optimize_duration(self, activities: list):
        """Optimize event duration based on activities"""
        total_duration = sum(act.get("estimated_duration_minutes", 60) for act in activities)
        return min(total_duration + 30, 480)  # Add 30min buffer, max 8 hours