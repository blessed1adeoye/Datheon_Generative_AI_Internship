
"""
BGIE Healthcare Multi-Tool AI Agent

Connects Google Gemini to custom Python tools
using LangChain's autonomous agent framework.
"""

import os
from pathlib import Path

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI

from app.prompts import SYSTEM_PROMPT
from tools.calculator import calculate
from tools.knowledge_search import search_healthcare_knowledge


# ---------------------------------------------------------
# ENVIRONMENT CONFIGURATION
# ---------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

load_dotenv(PROJECT_ROOT / ".env")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.1-flash-lite"
)


# ---------------------------------------------------------
# TOOL DEFINITIONS
# ---------------------------------------------------------

@tool
def calculator(expression: str) -> str:
    """Perform arithmetic calculations using a mathematical expression."""
    return calculate(expression)


@tool
def healthcare_knowledge_search(query: str) -> str:
    """Search the local healthcare knowledge base for HIM information."""
    return search_healthcare_knowledge(query)


AGENT_TOOLS = [
    calculator,
    healthcare_knowledge_search,
]


# ---------------------------------------------------------
# AGENT INITIALISATION
# ---------------------------------------------------------

def build_agent():
    """Create the Gemini-powered autonomous agent."""

    if not GEMINI_API_KEY:
        raise ValueError(
            "GEMINI_API_KEY is missing. "
            "Please configure it in the project's .env file."
        )

    model = ChatGoogleGenerativeAI(
        model=GEMINI_MODEL,
        google_api_key=GEMINI_API_KEY,
        temperature=0,
    )

    agent = create_agent(
        model=model,
        tools=AGENT_TOOLS,
        system_prompt=SYSTEM_PROMPT,
    )

    return agent


# ---------------------------------------------------------
# RESPONSE HANDLING
# ---------------------------------------------------------

def extract_text(content) -> str:
    """Convert the model response content into readable text."""

    if isinstance(content, str):
        return content

    if isinstance(content, list):
        text_parts = []

        for block in content:
            if isinstance(block, dict) and "text" in block:
                text_parts.append(block["text"])
            elif hasattr(block, "text"):
                text_parts.append(block.text)

        return "\n".join(text_parts)

    return str(content)


# ---------------------------------------------------------
# PUBLIC AGENT FUNCTION
# ---------------------------------------------------------

def run_agent(question: str) -> str:
    """
    Submit a question to the autonomous agent.

    Gemini decides whether to use the calculator,
    healthcare knowledge search, or answer directly.
    """

    if not question or not question.strip():
        return "Please enter a question."

    agent = build_agent()

    response = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": question.strip(),
                }
            ]
        }
    )

    final_message = response["messages"][-1]

    return extract_text(final_message.content).strip()
