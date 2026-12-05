
"""
BGIE™ Healthcare AI Chatbot
Database Management

Handles Neon PostgreSQL connections, persistent conversation
records and filtered conversation retrieval.
"""

from contextlib import contextmanager
from datetime import date, datetime, time, timezone
from typing import Iterator
from zoneinfo import ZoneInfo

import psycopg
from psycopg.rows import dict_row

from backend.config import DATABASE_URL


# ============================================================
# DATABASE CONFIGURATION
# ============================================================

TABLE_NAME = "chat_interactions"

LOCAL_TIMEZONE = ZoneInfo("Africa/Lagos")

ALLOWED_SOURCES = {
    "FastAPI Dashboard",
    "Streamlit",
}

ALLOWED_STATUSES = {
    "success",
    "failed",
}


# ============================================================
# DATABASE CONNECTION
# ============================================================

@contextmanager
def get_database_connection() -> Iterator[psycopg.Connection]:
    """
    Open a PostgreSQL connection and close it safely.
    """

    if not DATABASE_URL:
        raise RuntimeError(
            "DATABASE_URL is not configured. "
            "Check your .env file or deployment environment."
        )

    with psycopg.connect(
        DATABASE_URL,
        connect_timeout=20,
        row_factory=dict_row,
    ) as connection:
        yield connection


# ============================================================
# DATABASE INITIALIZATION
# ============================================================

def initialize_database() -> None:
    """
    Create the conversation table and indexes if they
    do not already exist.
    """

    create_table_sql = """
        CREATE TABLE IF NOT EXISTS chat_interactions (
            id BIGSERIAL PRIMARY KEY,

            session_id VARCHAR(100) NOT NULL,

            source VARCHAR(50) NOT NULL,

            question TEXT NOT NULL,

            answer TEXT,

            model VARCHAR(150),

            status VARCHAR(20) NOT NULL DEFAULT 'success',

            error_message TEXT,

            created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

            CONSTRAINT valid_chat_source
                CHECK (
                    source IN (
                        'FastAPI Dashboard',
                        'Streamlit'
                    )
                ),

            CONSTRAINT valid_chat_status
                CHECK (
                    status IN ('success', 'failed')
                )
        );
    """

    create_indexes_sql = """
        CREATE INDEX IF NOT EXISTS
            idx_chat_interactions_created_at
        ON chat_interactions (created_at DESC);

        CREATE INDEX IF NOT EXISTS
            idx_chat_interactions_session_id
        ON chat_interactions (session_id);

        CREATE INDEX IF NOT EXISTS
            idx_chat_interactions_source
        ON chat_interactions (source);
    """

    with get_database_connection() as connection:

        connection.execute(create_table_sql)

        connection.execute(create_indexes_sql)


# ============================================================
# SAVE CONVERSATION
# ============================================================

def save_interaction(
    session_id: str,
    source: str,
    question: str,
    answer: str | None,
    model: str | None,
    status: str = "success",
    error_message: str | None = None,
) -> int:
    """
    Save one question-and-response interaction.

    Failed requests can also be recorded, with a null
    answer and an appropriate failure status.
    """

    if not session_id or not session_id.strip():
        raise ValueError("A valid session ID is required.")

    if source not in ALLOWED_SOURCES:
        raise ValueError("Invalid conversation source.")

    if not isinstance(question, str) or not question.strip():
        raise ValueError("A valid question is required.")

    if status not in ALLOWED_STATUSES:
        raise ValueError("Invalid interaction status.")

    if status == "success" and (
        not isinstance(answer, str) or not answer.strip()
    ):
        raise ValueError(
            "A successful interaction requires an AI response."
        )

    insert_sql = """
        INSERT INTO chat_interactions (
            session_id,
            source,
            question,
            answer,
            model,
            status,
            error_message
        )
        VALUES (
            %s, %s, %s, %s, %s, %s, %s
        )
        RETURNING id;
    """

    with get_database_connection() as connection:

        record = connection.execute(
            insert_sql,
            (
                session_id.strip(),
                source,
                question.strip(),
                answer.strip() if answer else None,
                model,
                status,
                error_message,
            ),
        ).fetchone()

        return record["id"]


# ============================================================
# FETCH CONVERSATION ARCHIVE
# ============================================================

def fetch_interactions(
    start_date: date | None = None,
    end_date: date | None = None,
    source: str | None = None,
    limit: int = 50,
    offset: int = 0,
) -> tuple[list[dict], int]:
    """
    Retrieve saved interactions using optional filters.

    Date filters use Africa/Lagos local calendar dates.
    The end date is inclusive.

    Returns:
        A tuple containing:
        - A list of interaction records.
        - The total number of matching records.
    """

    if start_date and end_date and start_date > end_date:
        raise ValueError(
            "Start date cannot be later than end date."
        )

    if source is not None and source not in ALLOWED_SOURCES:
        raise ValueError("Invalid conversation source.")

    if not 1 <= limit <= 200:
        raise ValueError("Limit must be between 1 and 200.")

    if offset < 0:
        raise ValueError("Offset cannot be negative.")

    conditions = []
    parameters = []

    # --------------------------------------------------------
    # LOCAL DATE FILTERS
    # --------------------------------------------------------

    if start_date:

        local_start = datetime.combine(
            start_date,
            time.min,
            tzinfo=LOCAL_TIMEZONE,
        )

        utc_start = local_start.astimezone(timezone.utc)

        conditions.append("created_at >= %s")
        parameters.append(utc_start)

    if end_date:

        # Exclusive upper boundary: midnight after end date.
        local_end = datetime.combine(
            end_date,
            time.min,
            tzinfo=LOCAL_TIMEZONE,
        )

        next_day = local_end.replace(
            day=local_end.day
        )

        from datetime import timedelta

        utc_end = (
            next_day + timedelta(days=1)
        ).astimezone(timezone.utc)

        conditions.append("created_at < %s")
        parameters.append(utc_end)

    if source:

        conditions.append("source = %s")
        parameters.append(source)

    where_clause = (
        "WHERE " + " AND ".join(conditions)
        if conditions
        else ""
    )

    count_sql = f"""
        SELECT COUNT(*) AS total
        FROM chat_interactions
        {where_clause};
    """

    records_sql = f"""
        SELECT
            id,
            session_id,
            source,
            question,
            answer,
            model,
            status,
            error_message,
            created_at
        FROM chat_interactions
        {where_clause}
        ORDER BY created_at DESC, id DESC
        LIMIT %s
        OFFSET %s;
    """

    with get_database_connection() as connection:

        count_record = connection.execute(
            count_sql,
            tuple(parameters),
        ).fetchone()

        records = connection.execute(
            records_sql,
            tuple(parameters) + (limit, offset),
        ).fetchall()

        return records, count_record["total"]
