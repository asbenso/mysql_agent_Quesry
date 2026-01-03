#!/usr/bin/env python3
"""
ADK Web Server for the MySQL Natural Language Query Agent

This runs the agent with the ADK web interface on http://localhost:8000
"""

# Import the agent at module level so ADK can discover it
from nlq_db_agent.agent import root_agent

# Make it available at module level
__all__ = ['root_agent']

