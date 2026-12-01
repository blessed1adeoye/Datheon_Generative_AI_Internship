"""
BGIE™ Healthcare AI Chatbot
Connects Task 4 Streamlit to the existing Task 3 LangChain agent.
"""

import sys
from pathlib import Path

# Internship root directory.
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Task 3 project directory.
TASK3_ROOT = PROJECT_ROOT / "task_3_multi_tool_ai_agent"

# Register Task 3 as the import root.
# This supports its existing imports: app.* and tools.*.
if str(TASK3_ROOT) not in sys.path:
    sys.path.insert(0, str(TASK3_ROOT))

# Reuse the original Task 3 agent.
from app.agent import run_agent


def get_ai_response(question: str) -> str:
    """Send a question to the existing healthcare AI agent."""

    if not isinstance(question, str) or not question.strip():
        return "Please enter a valid question."

    return run_agent(question.strip())