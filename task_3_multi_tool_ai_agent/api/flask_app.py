
"""
BGIE™ Healthcare Multi-Tool AI Agent
Flask Application and API Routes
"""

from pathlib import Path

from flask import Flask, jsonify, request, render_template

from app.agent import run_agent
from app.site_content import SITE_CONFIG, PROFILE, ABOUT_PAGE, FOOTER


# ============================================================
# PROJECT CONFIGURATION
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

PRODUCT_NAME = SITE_CONFIG["name"]


# ============================================================
# FLASK APPLICATION
# ============================================================

app = Flask(
    __name__,
    template_folder=str(PROJECT_ROOT / "templates"),
    static_folder=str(PROJECT_ROOT / "static"),
)

# Make central website content available to all templates.
@app.context_processor
def inject_site_content():
    return {
        "site": SITE_CONFIG,
        "profile": PROFILE,
        "footer": FOOTER,
    }


# ============================================================
# HOME PAGE
# ============================================================

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


# ============================================================
# ABOUT ME PAGE
# ============================================================

@app.route("/about", methods=["GET"])
def about():
    return render_template("about.html", about=ABOUT_PAGE)


# ============================================================
# CHAT INTERFACE
# ============================================================

@app.route("/chat", methods=["GET"])
def chat_page():
    return render_template("chat.html")


# ============================================================
# HEALTH CHECK
# ============================================================

@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": PRODUCT_NAME,
    })


# ============================================================
# AI CHAT API
# ============================================================

@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "status": "error",
            "message": "A valid JSON request body is required.",
        }), 400

    question = data.get("question", "")

    if not isinstance(question, str) or not question.strip():
        return jsonify({
            "status": "error",
            "message": "Please provide a valid question.",
        }), 400

    try:
        answer = run_agent(question)

        return jsonify({
            "status": "success",
            "question": question,
            "answer": answer,
            "product": PRODUCT_NAME,
        }), 200

    except Exception:
        app.logger.exception("Agent execution failed")

        return jsonify({
            "status": "error",
            "message": (
                "The AI agent could not process your request. "
                "Please try again."
            ),
        }), 500


# ============================================================
# APPLICATION ENTRY POINT
# ============================================================

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=8765,
        debug=False,
    )
