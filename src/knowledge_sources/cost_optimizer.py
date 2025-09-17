class CostOptimizer:
    def __init__(self, blackboard):
        self.blackboard = blackboard
        
    def generate_optimization(self, event_id):
        """Generate optimization suggestions based on actual event data"""
        # Get the actual event recommendation
        event_data = self.blackboard.get_recommendation_by_id(event_id)
        
        if not event_data:
            return {"error": "Event not found"}
        
        # Generate optimizations based on actual data
        current_budget = event_data.get("budget_estimate", 0)
        current_participation = event_data.get("expected_participation", 0)
        activities = event_data.get("activity_suggestions", [])
        venues = event_data.get("venue_suggestions", [])
        
        # Calculate potential savings
        venue_savings = float(current_budget) * 0.15  # 15% savings on venue
        catering_savings = float(current_participation) * 25  # $25 per person on catering
        activity_savings = float(len(activities)) * 100  # $100 per activity optimization
        
        return {
            "type": "event_optimization",
            "payload": {
                "event_id": event_id,
                "original_event": event_data,
                "optimization_type": "comprehensive_optimization",
                "current_metrics": {
                    "budget": current_budget,
                    "participation": current_participation,
                    "duration": event_data.get("recommended_duration", 0),
                    "activities_count": len(activities)
                },
                "optimization_suggestions": {
                    "venue_optimization": f"Switch to cost-effective venue (-${venue_savings:.0f})",
                    "catering_optimization": f"Optimize catering for {current_participation} people (-${catering_savings:.0f})",
                    "activity_streamlining": f"Streamline {len(activities)} activities (-${activity_savings:.0f})",
                    "duration_optimization": "Reduce duration by 30 minutes for efficiency"
                },
                "potential_impact": {
                    "total_cost_savings": venue_savings + catering_savings + activity_savings,
                    "time_savings": 30,
                    "satisfaction_impact": "minimal to positive"
                },
                "implementation_effort": "Medium"
            }
        }