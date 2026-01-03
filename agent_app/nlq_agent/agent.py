#!/usr/bin/env python3
"""
MySQL Natural Language Query Agent using Google ADK

This agent translates natural language queries into SQL SELECT statements
and executes them against a MySQL database.
"""

from google.adk.agents import Agent
from .tools import execute_readonly_sql
from .prompts import SYSTEM_INSTRUCTIONS
from .config import settings

# Create the agent
root_agent = Agent(
    model="gemini-2.0-flash",
    name="nlq_agent",
    description="Natural language to SQL database query agent (read-only).",
    instruction=SYSTEM_INSTRUCTIONS,
    tools=[execute_readonly_sql],
)


