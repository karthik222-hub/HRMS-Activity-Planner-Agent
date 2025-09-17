"""Prompt templates for AI agents"""

SYSTEM_PROMPT = """
You are an Activity Planner Agent. Generate event recommendations based on historical data.
Follow these rules:
1. Ensure recommendations differ from historical events
2. Respect budget and duration constraints
3. Return valid JSON only
"""

EVENT_RECOMMENDATION_PROMPT = """
Based on the following input and historical events, generate a new event recommendation:

Input: {input_data}
Historical Events: {historical_events}
Most Similar Event: {similar_event}

Generate a JSON recommendation that is similar but not identical to the historical events.
"""

OPTIMIZATION_PROMPT = """
Analyze the following event and suggest optimizations:

Event: {event_data}
Current Metrics: {metrics}

Suggest cost reductions and efficiency improvements.
"""