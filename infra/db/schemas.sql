-- Core tables for Activity Planner Agent
CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- Input tables (read-only for agent)
CREATE TABLE IF NOT EXISTS events (
    id SERIAL PRIMARY KEY,
    event_type VARCHAR(100),
    date DATE,
    duration_minutes INTEGER,
    budget DECIMAL(10,2),
    venue VARCHAR(200),
    activities JSONB,
    expected_participation INTEGER,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS employees (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    department VARCHAR(50),
    role VARCHAR(50),
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS event_participants (
    id SERIAL PRIMARY KEY,
    event_id INTEGER REFERENCES events(id),
    employee_id INTEGER REFERENCES employees(id),
    role VARCHAR(50)
);

-- Output tables (agent writes here)
CREATE TABLE IF NOT EXISTS event_recommendations (
    id SERIAL PRIMARY KEY,
    event_type VARCHAR(100),
    target_audience JSONB,
    recommended_date DATE,
    recommended_duration INTEGER,
    budget_estimate DECIMAL(10,2),
    venue_suggestions JSONB,
    activity_suggestions JSONB,
    expected_participation INTEGER,
    reference_event_id INTEGER REFERENCES events(id),
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS event_optimizations (
    id SERIAL PRIMARY KEY,
    event_id INTEGER REFERENCES events(id),
    optimization_type VARCHAR(100),
    current_metrics JSONB,
    optimization_suggestions JSONB,
    potential_impact JSONB,
    implementation_effort VARCHAR(20),
    created_at TIMESTAMP DEFAULT NOW()
);