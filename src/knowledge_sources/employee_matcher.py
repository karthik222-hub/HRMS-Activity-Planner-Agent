class EmployeeMatcher:
    def __init__(self, blackboard):
        self.blackboard = blackboard
        
    def match_employees_to_roles(self, target_audience: dict, activities: list):
        """Match employees to activity roles based on availability and preferences"""
        departments = target_audience.get("departments", [])
        employees = self.blackboard.get_employees_by_departments(departments)
        
        matches = []
        for activity in activities:
            # Simple matching: assign first available employee per activity
            if employees:
                employee = employees[0]
                matches.append({
                    "activity": activity["name"],
                    "employee_id": employee["id"],
                    "role": "facilitator"
                })
                
        return matches