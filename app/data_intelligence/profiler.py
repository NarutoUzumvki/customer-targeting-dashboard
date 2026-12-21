
import pandas as pd
from pathlib import Path


def profile_file(file_path):
    """
    Load a CSV or Excel file and generate
    its data profiling report.
    """

    file_path = Path(file_path)
    extension = file_path.suffix.lower()

    if extension == ".csv":
        df = pd.read_csv(file_path, encoding="utf-8-sig")

    elif extension in [".xlsx", ".xls"]:
        df = pd.read_excel(file_path)

    else:
        raise ValueError("Unsupported file format")

    report = profile_dataframe(df)

    report["file_name"] = file_path.name
    report["file_format"] = extension.replace(".", "")

    return report


def profile_dataframe(df):
    """
    Analyze a DataFrame without modifying
    the original dataset.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Expected a Pandas DataFrame")

    if df.empty and len(df.columns) == 0:
        raise ValueError("Dataset contains no rows or columns")

    total_rows = len(df)
    total_columns = len(df.columns)

    # Dataset-level statistics
    duplicate_rows = int(df.duplicated().sum())

    total_missing = int(df.isna().sum().sum())

    total_cells = total_rows * total_columns

    missing_percentage = (
        round((total_missing / total_cells) * 100, 2)
        if total_cells else 0
    )

    columns_report = {}

    for column in df.columns:

        series = df[column]

        missing_count = int(series.isna().sum())
        unique_count = int(series.nunique(dropna=True))

        column_report = {
            "data_type": str(series.dtype),
            "total_values": total_rows,
            "missing_values": missing_count,
            "missing_percentage": (
                round(missing_count / total_rows * 100, 2)
                if total_rows else 0
            ),
            "unique_values": unique_count,
            "duplicate_values": int(
                series.dropna().duplicated().sum()
            ),
            "sample_values": [
                str(value)
                for value in series.dropna().head(5).tolist()
            ]
        }

        # Numerical column analysis
        if pd.api.types.is_numeric_dtype(series):

            if not pd.api.types.is_bool_dtype(series):

                column_report["statistics"] = {
                    "mean": self_safe(series.mean()),
                    "median": self_safe(series.median()),
                    "min": self_safe(series.min()),
                    "max": self_safe(series.max()),
                    "std": self_safe(series.std())
                }

        # Categorical column analysis
        elif (
            pd.api.types.is_object_dtype(series)
            or pd.api.types.is_string_dtype(series)
            or pd.api.types.is_bool_dtype(series)
        ):

            top_values = series.value_counts().head(5)

            column_report["top_values"] = [
                {
                    "value": str(value),
                    "count": int(count)
                }
                for value, count in top_values.items()
            ]

        # Datetime column analysis
        elif pd.api.types.is_datetime64_any_dtype(series):

            column_report["date_range"] = {
                "earliest": (
                    str(series.min()) if series.notna().any()
                    else None
                ),
                "latest": (
                    str(series.max()) if series.notna().any()
                    else None
                )
            }

        column_report["is_empty"] = bool(
            series.isna().all()
        )

        # column_report["is_constant"] = bool(
        #     unique_count <= 1 and total_rows > 0
        # )

        column_report["is_constant"] = bool(
            unique_count == 1
        )

        columns_report[str(column)] = column_report

    return {
        "dataset_summary": {
            "total_rows": total_rows,
            "total_columns": total_columns,
            "duplicate_rows": duplicate_rows,
            "missing_cells": total_missing,
            "missing_percentage": missing_percentage,
            "memory_usage_bytes": int(
                df.memory_usage(deep=True).sum()
            )
        },
        "columns": columns_report
    }


def self_safe(value):
    """Convert Pandas/NumPy values into JSON-safe values."""

    if pd.isna(value):
        return None

    return float(value)
