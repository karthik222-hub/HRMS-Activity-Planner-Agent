class ResourceAllocator:
    def __init__(self, blackboard):
        self.blackboard = blackboard
        
    def suggest_venues(self, event_type: str, expected_participation: int):
        """Suggest venues based on event type and size"""
        if expected_participation > 50:
            return ["Main Auditorium", "Convention Center"]
        elif expected_participation > 20:
            return ["Conference Room A", "Meeting Hall"]
        else:
            return ["Small Conference Room", "Breakout Room"]
            
    def estimate_budget(self, activities: list, participation: int):
        """Estimate budget based on activities and participation"""
        base_cost = participation * 50  # $50 per person base
        activity_cost = len(activities) * 200  # $200 per activity
        return base_cost + activity_cost