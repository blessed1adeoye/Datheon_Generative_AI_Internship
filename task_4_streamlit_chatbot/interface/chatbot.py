
"""
BGIE™ Healthcare AI Chatbot
Streamlit-to-FastAPI Connector

Connects the Streamlit frontend to the independent FastAPI backend.
Uses HTTP requests instead of importing the Task 3 LangChain agent.

All Streamlit interactions are submitted to FastAPI and persisted
in the shared Neon PostgreSQL conversation archive.
"""

import os
import uuid
from pathlib import Path

import requests
import streamlit as st
from dotenv import load_dotenv


# ============================================================
# PROJECT CONFIGURATION
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

ENV_FILE = PROJECT_ROOT / ".env"

load_dotenv(ENV_FILE)


# ============================================================
# STREAMLIT CLOUD SECRETS
# ============================================================

try:
    if "API_BASE_URL" in st.secrets:
        os.environ["API_BASE_URL"] = str(
            st.secrets["API_BASE_URL"]
        )

except Exception:
    # Local development uses the Task 4 .env file.
    pass


# ============================================================
# FASTAPI BACKEND CONFIGURATION
# ============================================================

API_BASE_URL = os.getenv(
    "API_BASE_URL",
    "https://datheon-task-4-healthcare-ai-backend.onrender.com",
).strip().rstrip("/")

CHAT_ENDPOINT = f"{API_BASE_URL}/chat"

REQUEST_TIMEOUT = 120


# ============================================================
# STREAMLIT SESSION MANAGEMENT
# ============================================================

SESSION_ID_KEY = "bgie_streamlit_session_id"


def get_streamlit_session_id() -> str:
    """
    Return a stable session ID for the current Streamlit session.

    The ID remains available across Streamlit reruns but is
    independent of the FastAPI Dashboard browser session.
    """

    if SESSION_ID_KEY not in st.session_state:
        st.session_state[SESSION_ID_KEY] = str(uuid.uuid4())

    return st.session_state[SESSION_ID_KEY]


# ============================================================
# AI RESPONSE FUNCTION
# ============================================================

def get_ai_response(
    question: str,
    history: list | None = None,
) -> str:
    """
    Send a question and conversation history to FastAPI.

    Every submitted question is identified as a Streamlit
    interaction and associated with the current session ID.

    Args:
        question: The user's current message.
        history: Previous conversation messages.

    Returns:
        The AI-generated response or a readable error message.
    """

    if not isinstance(question, str) or not question.strip():
        return "Please enter a valid question."

    if history is None:
        history = []

    if not isinstance(history, list):
        return "Invalid conversation history."

    payload = {
        "message": question.strip(),
        "history": history,
        "session_id": get_streamlit_session_id(),
        "source": "Streamlit",
    }

    try:

        response = requests.post(
            CHAT_ENDPOINT,
            json=payload,
            headers={
                "Accept": "application/json",
                "Content-Type": "application/json",
            },
            timeout=REQUEST_TIMEOUT,
        )

        try:
            data = response.json()

        except ValueError:
            return (
                "The AI backend returned an invalid response. "
                "Please try again later."
            )

        if not response.ok:

            detail = data.get(
                "detail",
                "The AI service could not process your request.",
            )

            return f"AI backend error ({response.status_code}): {detail}"

        answer = data.get("answer")

        if not isinstance(answer, str) or not answer.strip():
            return "The AI backend returned an empty response."

        return answer.strip()

    except requests.exceptions.Timeout:

        return (
            "The AI service took too long to respond. "
            "Please try again."
        )

    except requests.exceptions.ConnectionError:

        return (
            "Unable to connect to the BGIE AI backend. "
            "Please ensure the FastAPI service is running."
        )

    except requests.exceptions.RequestException:

        return (
            "A communication error occurred while contacting "
            "the BGIE AI backend."
        )
