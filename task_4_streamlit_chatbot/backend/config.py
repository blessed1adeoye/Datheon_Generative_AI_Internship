
"""
BGIE™ Healthcare AI Chatbot
Backend Configuration

Central configuration for local development and production.
"""

import os
from pathlib import Path

from dotenv import load_dotenv


# ============================================================
# PROJECT PATHS
# ============================================================

BACKEND_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BACKEND_DIR.parent
ENV_FILE = PROJECT_ROOT / ".env"


# ============================================================
# ENVIRONMENT CONFIGURATION
# ============================================================

# Local .env is optional. Render uses environment variables.
load_dotenv(ENV_FILE)


# ============================================================
# APPLICATION SETTINGS
# ============================================================

APP_NAME = "BGIE™ Healthcare AI Chatbot"

APP_DESCRIPTION = (
    "An AI-powered healthcare assistant developed by "
    "Blessedera GlowTechies Innovative Enterprises™."
)

APP_VERSION = "1.0.0"


# ============================================================
# GEMINI CONFIGURATION
# ============================================================

GEMINI_API_KEY = os.getenv(
    "GEMINI_API_KEY", ""
).strip()

GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.1-flash-lite",
).strip()


# ============================================================
# API CONFIGURATION
# ============================================================

API_HOST = os.getenv(
    "API_HOST",
    "127.0.0.1",
).strip()

API_PORT = int(
    os.getenv("PORT", os.getenv("API_PORT", "8000"))
)

API_BASE_URL = os.getenv(
    "API_BASE_URL",
    f"http://{API_HOST}:{API_PORT}",
).rstrip("/")


# ============================================================
# DATABASE CONFIGURATION
# ============================================================

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "",
).strip()