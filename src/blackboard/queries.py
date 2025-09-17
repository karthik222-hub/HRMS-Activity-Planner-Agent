"""Central SQL queries for the blackboard"""

GET_HISTORICAL_EVENTS = """
    SELECT e.*, 
           COALESCE(json_agg(
               json_build_object('employee_id', ep.employee_id, 'role', ep.role)
           ) FILTER (WHERE ep.id IS NOT NULL), '[]'::json) as participants
    FROM events e
    LEFT JOIN event_participants ep ON e.id = ep.event_id
    GROUP BY e.id
    ORDER BY e.date DESC
"""

GET_EMPLOYEES_BY_DEPT = """
    SELECT * FROM employees WHERE department = ANY(%s)
"""

INSERT_RECOMMENDATION = """
    INSERT INTO event_recommendations 
    (event_type, target_audience, recommended_date, recommended_duration, 
     budget_estimate, venue_suggestions, activity_suggestions, 
     expected_participation, reference_event_id)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s) RETURNING id
"""

INSERT_OPTIMIZATION = """
    INSERT INTO event_optimizations 
    (event_id, optimization_type, current_metrics, optimization_suggestions, 
     potential_impact, implementation_effort)
    VALUES (%s, %s, %s, %s, %s, %s) RETURNING id
"""