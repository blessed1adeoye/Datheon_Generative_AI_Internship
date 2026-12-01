
"""
BGIE™ Structured AI Extraction Studio

Datheon Python + Generative AI & LangChain Internship
Task 1: Structured LLM Prompt Pipeline & JSON Extractor

Developer:
    Omobuwa Blessed Adeoye

Organisation:
    Blessedera GlowTechies Innovative Enterprises™

Framework:
    Flask

AI:
    Google Gemini

Validation:
    Pydantic
"""

import json
import logging

from datetime import datetime, timezone
from pathlib import Path

from flask import (
    Flask,
    jsonify,
    render_template,
    request,
    send_file,
)

from app.extractor import extract_document

from app.site_content import (
    SITE_CONFIG,
    NAVIGATION,
    PROFILE,
    HOME_PAGE,
    ABOUT_PAGE,
    EXTRACTOR_PAGE,
    TECHNOLOGIES,
    FOOTER,
)


# ============================================================
# PROJECT CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

TEMPLATE_DIR = BASE_DIR / "templates"
STATIC_DIR = BASE_DIR / "static"
SAMPLE_DIR = BASE_DIR / "sample_documents"
OUTPUT_DIR = BASE_DIR / "output"

PRODUCT_NAME = SITE_CONFIG["name"]
DEVELOPER = SITE_CONFIG["developer"]
ORGANISATION = SITE_CONFIG["organisation"]

SUPPORTED_DOCUMENTS = {
    item["value"]: item["label"]
    for item in EXTRACTOR_PAGE["supported_documents"]
}

SAMPLE_FILES = {
    "invoice": SAMPLE_DIR / "sample_invoice.txt",
    "resume": SAMPLE_DIR / "sample_resume.txt",
}

MAX_DOCUMENT_LENGTH = 100_000
MAX_REQUEST_SIZE = 2 * 1024 * 1024


# ============================================================
# FLASK APPLICATION
# ============================================================

app = Flask(
    __name__,
    template_folder=str(TEMPLATE_DIR),
    static_folder=str(STATIC_DIR),
)

app.config["MAX_CONTENT_LENGTH"] = MAX_REQUEST_SIZE
app.config["JSON_SORT_KEYS"] = False

app.logger.setLevel(logging.INFO)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ============================================================
# TEMPLATE CONTEXT
# ============================================================

def get_template_context(**extra):
    """
    Provide shared backend-managed content to website templates.

    All website content is supplied from app/site_content.py.
    """

    context = {
        "site": SITE_CONFIG,
        "navigation": NAVIGATION,
        "profile": PROFILE,
        "technologies": TECHNOLOGIES,
        "footer": FOOTER,

        # Backward-compatible template variables.
        "product_name": PRODUCT_NAME,
        "developer": DEVELOPER,
        "organisation": ORGANISATION,
    }

    context.update(extra)

    return context


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def valid_document_type(document_type):
    """Check whether a supported document type was supplied."""

    return (
        isinstance(document_type, str)
        and document_type.lower().strip() in SUPPORTED_DOCUMENTS
    )


def json_error(message, status_code=400):
    """Return a consistent JSON error response."""

    return jsonify({
        "status": "error",
        "message": message,
    }), status_code


def get_json_body():
    """Safely retrieve a JSON request body."""

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return None

    return data


# ============================================================
# HOME PAGE
# ============================================================

@app.route("/", methods=["GET"])
def index():
    """Render the backend-managed landing page."""

    return render_template(
        "index.html",
        **get_template_context(
            home=HOME_PAGE,
        ),
    )


# ============================================================
# ABOUT ME PAGE
# ============================================================

@app.route("/about", methods=["GET"])
def about():
    """Render the backend-managed developer profile page."""

    return render_template(
        "about.html",
        **get_template_context(
            about=ABOUT_PAGE,
        ),
    )


# ============================================================
# DOCUMENT EXTRACTION INTERFACE
# ============================================================

@app.route("/extractor", methods=["GET"])
def extractor_page():
    """Render the document extraction workspace."""

    return render_template(
        "extractor.html",
        **get_template_context(
            extractor=EXTRACTOR_PAGE,
        ),
    )


# ============================================================
# SAMPLE DOCUMENT ENDPOINT
# ============================================================

@app.route("/sample/<document_type>", methods=["GET"])
def load_sample(document_type):
    """
    Load an existing sample document.

    Supported:
        /sample/invoice
        /sample/resume
    """

    document_type = document_type.lower().strip()

    if document_type not in SAMPLE_FILES:
        return json_error(
            "Unsupported sample document type.",
            400,
        )

    sample_path = SAMPLE_FILES[document_type]

    if not sample_path.is_file():
        return json_error(
            "The requested sample document was not found.",
            404,
        )

    try:
        document_text = sample_path.read_text(
            encoding="utf-8"
        )

        return jsonify({
            "status": "success",
            "document_type": document_type,
            "document_label": SUPPORTED_DOCUMENTS[document_type],
            "document_text": document_text,
        }), 200

    except OSError:

        app.logger.exception(
            "Unable to read the %s sample document.",
            document_type,
        )

        return json_error(
            "Unable to read the sample document.",
            500,
        )


# ============================================================
# AI DOCUMENT EXTRACTION API
# ============================================================

@app.route("/extract", methods=["POST"])
def extract():
    """
    Extract structured information from invoice or résumé text.

    Request JSON:
        {
            "document_type": "invoice",
            "document_text": "Document contents..."
        }
    """

    data = get_json_body()

    if data is None:
        return json_error(
            "A valid JSON request body is required.",
            400,
        )

    document_text = data.get("document_text", "")
    document_type = data.get("document_type", "")

    if not isinstance(document_text, str):
        return json_error(
            "Document text must be a string.",
            400,
        )

    document_text = document_text.strip()

    if not document_text:
        return json_error(
            "Please provide document text.",
            400,
        )

    if len(document_text) > MAX_DOCUMENT_LENGTH:
        return json_error(
            f"Document text exceeds the maximum limit of "
            f"{MAX_DOCUMENT_LENGTH:,} characters.",
            413,
        )

    if not valid_document_type(document_type):
        return json_error(
            "Choose either invoice or resume.",
            400,
        )

    document_type = document_type.lower().strip()

    try:

        extracted_data = extract_document(
            document_text=document_text,
            document_type=document_type,
        )

        result = extracted_data.model_dump(mode="json")

        app.logger.info(
            "Successful %s extraction.",
            document_type,
        )

        return jsonify({
            "status": "success",
            "message": (
                "Document extracted and validated successfully."
            ),
            "product": PRODUCT_NAME,
            "document_type": document_type,
            "document_label": SUPPORTED_DOCUMENTS[document_type],
            "result": result,
        }), 200

    except ValueError as error:

        app.logger.warning(
            "Document validation or extraction error: %s",
            error,
        )

        return json_error(
            str(error),
            400,
        )

    except Exception:

        app.logger.exception(
            "Unexpected document extraction failure."
        )

        return json_error(
            "The extraction service could not process this "
            "document. Please check the API configuration "
            "and try again.",
            500,
        )


# ============================================================
# JSON DOWNLOAD ENDPOINT
# ============================================================

@app.route("/download", methods=["POST"])
def download_result():
    """
    Generate and download a structured JSON extraction result.
    """

    data = get_json_body()

    if data is None:
        return json_error(
            "Invalid download request.",
            400,
        )

    result = data.get("result")
    document_type = data.get("document_type", "")

    if not isinstance(result, dict):
        return json_error(
            "No valid extraction result was provided.",
            400,
        )

    if not valid_document_type(document_type):
        return json_error(
            "Invalid document type.",
            400,
        )

    document_type = document_type.lower().strip()

    timestamp = datetime.now(
        timezone.utc
    ).strftime("%Y%m%d_%H%M%S_%f")

    filename = (
        f"{document_type}_extraction_{timestamp}.json"
    )

    output_path = OUTPUT_DIR / filename

    try:

        with output_path.open(
            "w",
            encoding="utf-8",
        ) as json_file:

            json.dump(
                result,
                json_file,
                indent=4,
                ensure_ascii=False,
            )

        return send_file(
            output_path,
            as_attachment=True,
            download_name=filename,
            mimetype="application/json",
        )

    except OSError:

        app.logger.exception(
            "Unable to generate JSON download."
        )

        return json_error(
            "Unable to generate the JSON download.",
            500,
        )


# ============================================================
# HEALTH CHECK
# ============================================================

@app.route("/health", methods=["GET"])
def health():
    """Application health-check endpoint."""

    return jsonify({
        "status": "healthy",
        "service": PRODUCT_NAME,
        "developer": DEVELOPER,
        "organisation": ORGANISATION,
    }), 200


# ============================================================
# ERROR HANDLERS
# ============================================================

@app.errorhandler(404)
def page_not_found(error):

    if request.path.startswith(
        ("/extract", "/sample", "/download", "/health")
    ):
        return json_error(
            "The requested API endpoint was not found.",
            404,
        )

    return (
        render_template(
            "index.html",
            **get_template_context(
                home=HOME_PAGE,
            ),
        ),
        404,
    )


@app.errorhandler(413)
def request_too_large(error):

    return json_error(
        "The submitted request is too large.",
        413,
    )


@app.errorhandler(500)
def internal_server_error(error):

    app.logger.exception(
        "An internal application error occurred."
    )

    return json_error(
        "An unexpected server error occurred.",
        500,
    )


# ============================================================
# APPLICATION ENTRY POINT
# ============================================================

if __name__ == "__main__":

    print("=" * 65)
    print(PRODUCT_NAME.upper())
    print("=" * 65)

    print(f"Developer: {DEVELOPER}")
    print(f"Organisation: {ORGANISATION}")

    print("\nAvailable website pages:")
    print("1. Home:       http://127.0.0.1:8766/")
    print("2. About Me:   http://127.0.0.1:8766/about")
    print("3. Extractor:  http://127.0.0.1:8766/extractor")

    print("\nAPI endpoints:")
    print("1. Extraction: http://127.0.0.1:8766/extract")
    print("2. Health:     http://127.0.0.1:8766/health")

    print("\nStarting Flask application...")
    print("=" * 65)

    app.run(
        host="127.0.0.1",
        port=8766,
        debug=False,
    )
