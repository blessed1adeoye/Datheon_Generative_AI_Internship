
"""
BGIE™ Healthcare AI Chatbot
Connects Task 4 Streamlit to the Task 3 LangChain agent.
Supports local .env configuration and Streamlit Cloud secrets.
"""

import os
import sys
from pathlib import Path

# Internship repository root.
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Task 3 project directory.
TASK3_ROOT = PROJECT_ROOT / "task_3_multi_tool_ai_agent"

# Register Task 3 as the import root.
if str(TASK3_ROOT) not in sys.path:
    sys.path.insert(0, str(TASK3_ROOT))

# Load Streamlit Cloud secrets before importing the Task 3 agent.
try:
    import streamlit as st

    if "GEMINI_API_KEY" in st.secrets:
        os.environ["GEMINI_API_KEY"] = str(
            st.secrets["GEMINI_API_KEY"]
        )

    if "GEMINI_MODEL" in st.secrets:
        os.environ["GEMINI_MODEL"] = str(
            st.secrets["GEMINI_MODEL"]
        )

except Exception:
    # Local development can use Task 3's .env file instead.
    pass


# Import the existing Task 3 agent.
from app.agent import run_agent


def get_ai_response(question: str) -> str:
    """Send a question to the healthcare AI agent."""

    if not isinstance(question, str) or not question.strip():
        return "Please enter a valid question."

    return run_agent(question.strip())
