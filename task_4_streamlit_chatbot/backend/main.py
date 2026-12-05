
"""
BGIE™ Healthcare AI Chatbot
FastAPI Application

Provides the REST API, web dashboard, persistent
conversation management, archive retrieval and Excel exports
through Neon PostgreSQL.
"""

from io import BytesIO
from pathlib import Path
from datetime import date
from typing import Literal
from uuid import uuid4
from zoneinfo import ZoneInfo

from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from pydantic import BaseModel, Field
from starlette.concurrency import run_in_threadpool

from backend.config import (
    APP_DESCRIPTION,
    APP_NAME,
    APP_VERSION,
    DATABASE_URL,
    GEMINI_API_KEY,
    GEMINI_MODEL,
)

from backend.database import (
    fetch_interactions,
    save_interaction,
)

from backend.gemini_service import generate_response


# ============================================================
# DIRECTORY AND APPLICATION CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

TEMPLATES_DIR = BASE_DIR / "templates"

STATIC_DIR = BASE_DIR / "static"

LOCAL_TIMEZONE = ZoneInfo("Africa/Lagos")

ARCHIVE_PAGE_SIZE = 20

EXPORT_BATCH_SIZE = 200


# ============================================================
# FASTAPI APPLICATION
# ============================================================

app = FastAPI(
    title=APP_NAME,
    description=APP_DESCRIPTION,
    version=APP_VERSION,
    docs_url="/docs",
    redoc_url="/redoc",
)


# ============================================================
# STATIC FILES AND TEMPLATES
# ============================================================

app.mount(
    "/static",
    StaticFiles(directory=str(STATIC_DIR)),
    name="static",
)

templates = Jinja2Templates(
    directory=str(TEMPLATES_DIR)
)


# ============================================================
# REQUEST AND RESPONSE MODELS
# ============================================================

class ChatMessage(BaseModel):

    role: Literal["user", "assistant"]

    content: str = Field(
        min_length=1,
        max_length=12000,
    )


class ChatRequest(BaseModel):

    message: str = Field(
        min_length=1,
        max_length=12000,
    )

    history: list[ChatMessage] = Field(
        default_factory=list,
        max_length=30,
    )

    session_id: str | None = Field(
        default=None,
        min_length=1,
        max_length=100,
    )

    source: Literal[
        "FastAPI Dashboard",
        "Streamlit",
    ] = "FastAPI Dashboard"


class ChatResponse(BaseModel):

    status: str

    message: str

    answer: str

    model: str

    session_id: str

    interaction_id: int


# ============================================================
# DASHBOARD
# ============================================================

@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    """
    Render the BGIE API dashboard.
    """

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "app_name": APP_NAME,
            "app_version": APP_VERSION,
            "gemini_model": GEMINI_MODEL,
            "api_configured": bool(GEMINI_API_KEY),
        },
    )


# ============================================================
# ROOT HEALTH CHECK
# ============================================================

@app.get("/health")
async def health_check():
    """
    Return API service configuration status.
    """

    return {
        "status": "healthy",
        "application": APP_NAME,
        "version": APP_VERSION,
        "gemini_configured": bool(GEMINI_API_KEY),
        "gemini_model": GEMINI_MODEL,
        "database_configured": bool(DATABASE_URL),
    }


# ============================================================
# ARCHIVE DATE VALIDATION
# ============================================================

def validate_archive_dates(
    start_date: date | None,
    end_date: date | None,
) -> None:
    """
    Validate archive date ranges.
    """

    if (
        start_date is not None
        and end_date is not None
        and start_date > end_date
    ):
        raise HTTPException(
            status_code=422,
            detail="Start date cannot be later than end date.",
        )


# ============================================================
# CONVERSATION ARCHIVE API
# ============================================================

@app.get("/api/interactions")
async def get_interactions(
    start_date: date | None = Query(
        default=None,
        description="Filter from this date in Africa/Lagos.",
    ),
    end_date: date | None = Query(
        default=None,
        description="Filter through this date in Africa/Lagos.",
    ),
    source: Literal[
        "FastAPI Dashboard",
        "Streamlit",
    ] | None = Query(
        default=None,
        description="Filter by application interface.",
    ),
    limit: int = Query(
        default=ARCHIVE_PAGE_SIZE,
        ge=1,
        le=200,
    ),
    offset: int = Query(
        default=0,
        ge=0,
    ),
):
    """
    Retrieve persistent conversation records.

    Supports date filtering, source filtering and pagination.
    """

    validate_archive_dates(
        start_date,
        end_date,
    )

    try:

        records, total = await run_in_threadpool(
            fetch_interactions,
            start_date,
            end_date,
            source,
            limit,
            offset,
        )

        formatted_records = []

        for record in records:

            created_at = record.get("created_at")

            if created_at is not None:

                created_at = created_at.astimezone(
                    LOCAL_TIMEZONE
                ).isoformat()

            formatted_records.append({
                "id": record.get("id"),
                "session_id": record.get("session_id"),
                "source": record.get("source"),
                "question": record.get("question"),
                "answer": record.get("answer"),
                "model": record.get("model"),
                "status": record.get("status"),
                "error_message": record.get("error_message"),
                "created_at": created_at,
            })

        return {
            "status": "success",
            "total": total,
            "limit": limit,
            "offset": offset,
            "records": formatted_records,
        }

    except HTTPException:
        raise

    except Exception as error:

        print(
            "BGIE archive retrieval error: "
            f"{type(error).__name__}"
        )

        raise HTTPException(
            status_code=503,
            detail="The conversation archive is temporarily unavailable.",
        ) from error


# ============================================================
# EXCEL EXPORT HELPERS
# ============================================================

def style_export_worksheet(worksheet) -> None:
    """
    Apply readable formatting to the Excel worksheet.
    """

    header_fill = PatternFill(
        fill_type="solid",
        fgColor="0F766E",
    )

    header_font = Font(
        bold=True,
        color="FFFFFF",
        size=11,
    )

    for cell in worksheet[1]:

        cell.fill = header_fill

        cell.font = header_font

        cell.alignment = Alignment(
            horizontal="center",
            vertical="center",
            wrap_text=True,
        )

    worksheet.freeze_panes = "A2"

    worksheet.auto_filter.ref = worksheet.dimensions

    column_widths = {
        "A": 12,
        "B": 24,
        "C": 22,
        "D": 34,
        "E": 55,
        "F": 65,
        "G": 25,
        "H": 14,
        "I": 45,
    }

    for column, width in column_widths.items():

        worksheet.column_dimensions[column].width = width

    for row in worksheet.iter_rows(min_row=2):

        for cell in row:

            cell.alignment = Alignment(
                vertical="top",
                wrap_text=True,
            )


# ============================================================
# EXCEL EXPORT ENDPOINT
# ============================================================

@app.get("/api/interactions/export")
async def export_interactions(
    start_date: date | None = Query(
        default=None,
    ),
    end_date: date | None = Query(
        default=None,
    ),
    source: Literal[
        "FastAPI Dashboard",
        "Streamlit",
    ] | None = Query(
        default=None,
    ),
):
    """
    Export archived conversation records as an Excel workbook.

    The workbook is generated in memory. It is not stored
    on the Render filesystem or inside Neon PostgreSQL.
    """

    validate_archive_dates(
        start_date,
        end_date,
    )

    try:

        workbook = Workbook()

        worksheet = workbook.active

        worksheet.title = "Conversation Archive"

        headers = [
            "Record ID",
            "Timestamp (Africa/Lagos)",
            "Source",
            "Session ID",
            "Question",
            "AI Response",
            "Model",
            "Status",
            "Error Message",
        ]

        worksheet.append(headers)

        offset = 0

        while True:

            records, total = await run_in_threadpool(
                fetch_interactions,
                start_date,
                end_date,
                source,
                EXPORT_BATCH_SIZE,
                offset,
            )

            if not records:
                break

            for record in records:

                created_at = record.get("created_at")

                if created_at is not None:

                    created_at = created_at.astimezone(
                        LOCAL_TIMEZONE
                    ).strftime("%Y-%m-%d %H:%M:%S")

                worksheet.append([
                    record.get("id"),
                    created_at,
                    record.get("source"),
                    record.get("session_id"),
                    record.get("question"),
                    record.get("answer"),
                    record.get("model"),
                    record.get("status"),
                    record.get("error_message"),
                ])

            offset += len(records)

            if offset >= total:
                break

        style_export_worksheet(worksheet)

        worksheet.row_dimensions[1].height = 32

        output = BytesIO()

        workbook.save(output)

        output.seek(0)

        filename = "BGIE_Conversation_Archive.xlsx"

        if start_date and end_date:

            filename = (
                f"BGIE_Conversation_Archive_"
                f"{start_date}_{end_date}.xlsx"
            )

        elif start_date:

            filename = (
                f"BGIE_Conversation_Archive_From_{start_date}.xlsx"
            )

        elif end_date:

            filename = (
                f"BGIE_Conversation_Archive_Until_{end_date}.xlsx"
            )

        if source == "FastAPI Dashboard":

            filename = filename.replace(
                ".xlsx",
                "_Dashboard.xlsx",
            )

        elif source == "Streamlit":

            filename = filename.replace(
                ".xlsx",
                "_Streamlit.xlsx",
            )

        return StreamingResponse(
            output,
            media_type=(
                "application/vnd.openxmlformats-officedocument."
                "spreadsheetml.sheet"
            ),
            headers={
                "Content-Disposition": (
                    f'attachment; filename="{filename}"'
                ),
            },
        )

    except HTTPException:
        raise

    except Exception as error:

        print(
            "BGIE Excel export error: "
            f"{type(error).__name__}"
        )

        raise HTTPException(
            status_code=503,
            detail="The conversation archive could not be exported.",
        ) from error


# ============================================================
# SAVE FAILED INTERACTION
# ============================================================

async def record_failed_interaction(
    session_id: str,
    source: str,
    question: str,
    error_message: str,
) -> None:
    """
    Record a failed AI interaction in Neon.
    """

    try:

        await run_in_threadpool(
            save_interaction,
            session_id,
            source,
            question,
            None,
            GEMINI_MODEL,
            "failed",
            error_message,
        )

    except Exception as database_error:

        print(
            "BGIE conversation failure could not be recorded: "
            f"{type(database_error).__name__}"
        )


# ============================================================
# CHAT ENDPOINT
# ============================================================

@app.post(
    "/chat",
    response_model=ChatResponse,
)
async def chat(request: ChatRequest):
    """
    Generate an AI response and persist the interaction.

    The synchronous Gemini and PostgreSQL operations run
    in worker threads to avoid blocking FastAPI's event loop.
    """

    session_id = (
        request.session_id.strip()
        if request.session_id
        else uuid4().hex
    )

    question = request.message.strip()

    history = [
        item.model_dump()
        for item in request.history
    ]

    # --------------------------------------------------------
    # GENERATE GEMINI RESPONSE
    # --------------------------------------------------------

    try:

        answer = await run_in_threadpool(
            generate_response,
            question,
            history,
        )

    except ValueError as error:

        await record_failed_interaction(
            session_id,
            request.source,
            question,
            str(error),
        )

        raise HTTPException(
            status_code=400,
            detail=str(error),
        ) from error

    except RuntimeError as error:

        await record_failed_interaction(
            session_id,
            request.source,
            question,
            str(error),
        )

        raise HTTPException(
            status_code=503,
            detail=str(error),
        ) from error

    except Exception as error:

        print(
            "BGIE Gemini API error: "
            f"{type(error).__name__}"
        )

        await record_failed_interaction(
            session_id,
            request.source,
            question,
            "The AI service could not process the request.",
        )

        raise HTTPException(
            status_code=502,
            detail=(
                "The AI service could not process your request. "
                "Please try again later."
            ),
        ) from error

    # --------------------------------------------------------
    # SAVE SUCCESSFUL INTERACTION
    # --------------------------------------------------------

    try:

        interaction_id = await run_in_threadpool(
            save_interaction,
            session_id,
            request.source,
            question,
            answer,
            GEMINI_MODEL,
            "success",
            None,
        )

    except Exception as error:

        print(
            "BGIE database save error: "
            f"{type(error).__name__}"
        )

        raise HTTPException(
            status_code=503,
            detail=(
                "The AI response was generated, but the "
                "conversation could not be saved. "
                "Please try again later."
            ),
        ) from error

    # --------------------------------------------------------
    # RETURN RESPONSE
    # --------------------------------------------------------

    return ChatResponse(
        status="success",
        message=question,
        answer=answer,
        model=GEMINI_MODEL,
        session_id=session_id,
        interaction_id=interaction_id,
    )
