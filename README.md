# Activity Planner Agent

A minimal multi-agent system using the Blackboard Pattern for activity planning. The agent reads historical events from Postgres, computes similarity scores, and generates non-duplicate activity recommendations.

## Core Rules

1. **Read-only access**: Reads from input tables (events, employees, etc.)
2. **Similarity-first**: Finds most similar historical events using weighted scoring
3. **No duplicates**: Ensures recommendations differ from historical events
4. **JSON output**: Returns structured JSON for database insertion

## Quick Start

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment:
```bash
# Edit .env with your Postgres connection
```

3. Run the FastAPI server:
```bash
python start_server.py
```

4. Create activity plans with minimal input:
```bash
curl -X POST "http://localhost:8001/recommendations" \
  -H "Content-Type: application/json" \
  -d '{
    "event_type": "team_building",
    "recommended_date": "2024-03-15",
    "expected_participation": 30
  }'
```

5. Access API Documentation: http://localhost:8001/docs

## Architecture

- **Blackboard**: Postgres database wrapper with similarity computation
- **Controller**: Orchestrates the planning process
- **Event Recommender**: Generates activity recommendations
- **JSON Output**: Structured responses for database insertion

## Similarity Scoring

- Event type: 30%
- Budget similarity: 25% 
- Participation similarity: 25%
- Activity overlap: 20%

## Constraints

- Duration ≤ 8 hours (480 minutes)
- Budget > 0
- Expected participation ≤ department headcount
- At least one field must differ from historical events