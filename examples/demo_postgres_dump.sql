-- Demo data for Activity Planner Agent

INSERT INTO employees (name, department, role) VALUES
('John Doe', 'Engineering', 'Senior Developer'),
('Jane Smith', 'HR', 'HR Manager'),
('Bob Johnson', 'Marketing', 'Marketing Lead'),
('Alice Brown', 'Engineering', 'Team Lead');

INSERT INTO events (event_type, date, duration_minutes, budget, venue, activities, expected_participation) VALUES
('team_building', '2024-01-15', 240, 5000.00, 'Conference Room A', 
 '[{"name": "Escape Room", "description": "Team puzzle solving", "estimated_duration_minutes": 120}]', 25),
('training', '2024-01-20', 480, 8000.00, 'Training Center', 
 '[{"name": "Technical Workshop", "description": "Skills development", "estimated_duration_minutes": 360}]', 40);

INSERT INTO event_participants (event_id, employee_id, role) VALUES
(1, 1, 'participant'),
(1, 2, 'facilitator'),
(2, 3, 'participant'),
(2, 4, 'facilitator');