
import json

from app.db import get_connection


def save_dataset_metadata(
    filename,
    file_type,
    file_size,
    profile_report,
    cleaning_report=None,
    validation_report=None,
    status="uploaded"
):
    """
    Save dataset metadata and processing reports
    into the uploaded_datasets MySQL table.
    """

    if not isinstance(profile_report, dict):
        raise TypeError("profile_report must be a dictionary")

    dataset_summary = profile_report.get("dataset_summary")

    if not isinstance(dataset_summary, dict):
        raise ValueError("Invalid profiling report structure")

    total_rows = dataset_summary.get("total_rows", 0)
    total_columns = dataset_summary.get("total_columns", 0)

    query = """
        INSERT INTO uploaded_datasets (
            filename,
            file_type,
            total_rows,
            total_columns,
            file_size,
            profile_summary,
            cleaning_report,
            validation_report,
            status
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        filename,
        file_type.lower(),
        total_rows,
        total_columns,
        file_size,
        json.dumps(profile_report, default=str),
        json.dumps(cleaning_report, default=str)
        if cleaning_report is not None else None,
        json.dumps(validation_report, default=str)
        if validation_report is not None else None,
        status
    )

    conn = get_connection()
    cursor = None

    try:
        cursor = conn.cursor()
        cursor.execute(query, values)
        conn.commit()

        return cursor.lastrowid

    except Exception:
        conn.rollback()
        raise

    finally:
        if cursor:
            cursor.close()

        conn.close()


def _format_dataset_record(record):
    """Convert JSON fields and timestamps into Python-friendly values."""

    json_fields = [
        "profile_summary",
        "cleaning_report",
        "validation_report"
    ]

    for field in json_fields:
        value = record.get(field)

        if isinstance(value, str):
            record[field] = json.loads(value)

    uploaded_at = record.get("uploaded_at")

    if uploaded_at is not None:
        record["uploaded_at"] = uploaded_at.isoformat(sep=" ")

    return record


def get_dataset_by_id(dataset_id):
    """Retrieve a dataset using its unique ID."""

    query = """
        SELECT *
        FROM uploaded_datasets
        WHERE id = %s
    """

    conn = get_connection()
    cursor = None

    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(query, (dataset_id,))

        record = cursor.fetchone()

        if record is None:
            return None

        return _format_dataset_record(record)

    finally:
        if cursor:
            cursor.close()

        conn.close()


def get_all_datasets():
    """Retrieve all uploaded datasets, newest first."""

    query = """
        SELECT *
        FROM uploaded_datasets
        ORDER BY uploaded_at DESC, id DESC
    """

    conn = get_connection()
    cursor = None

    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(query)

        records = cursor.fetchall()

        return [
            _format_dataset_record(record)
            for record in records
        ]

    finally:
        if cursor:
            cursor.close()

        conn.close()
