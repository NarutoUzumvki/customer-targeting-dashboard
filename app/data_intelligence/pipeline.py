
import os

from app.data_intelligence.profiler import profile_file
from app.data_intelligence.cleaner import clean_dataframe
from app.data_intelligence.validator import validate_dataframe
from app.data_intelligence.database import save_dataset_metadata


def process_dataset(
    file_path,
    cleaning_options=None,
    validation_rules=None
):
    """
    Complete dataset processing workflow:

    1. Profile the original dataset.
    2. Load the dataset into a DataFrame.
    3. Clean the dataset.
    4. Validate the cleaned dataset.
    5. Save processing metadata in MySQL.
    """

    if not os.path.isfile(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    cleaning_options = cleaning_options or {}

    filename = os.path.basename(file_path)
    file_size = os.path.getsize(file_path)
    file_type = os.path.splitext(filename)[1].lstrip(".").lower()

    if file_type not in ("csv", "xlsx"):
        raise ValueError("Only CSV and XLSX files are supported.")

    # STEP 1: Profile the original dataset
    profile_report = profile_file(file_path)

    # STEP 2: Load the original dataset
    import pandas as pd

    if file_type == "csv":
        df = pd.read_csv(file_path, encoding="utf-8-sig")
    else:
        df = pd.read_excel(file_path)

    # STEP 3: Clean the dataset
    cleaned_df, cleaning_report = clean_dataframe(
        df,
        **cleaning_options
    )

    # STEP 4: Validate the cleaned dataset
    validation_report = validate_dataframe(
        cleaned_df,
        rules=validation_rules
    )

    # STEP 5: Save metadata in MySQL
    status = (
        "completed"
        if validation_report["is_valid"]
        else "completed_with_issues"
    )

    dataset_id = save_dataset_metadata(
        filename=filename,
        file_type=file_type,
        file_size=file_size,
        profile_report=profile_report,
        cleaning_report=cleaning_report,
        validation_report=validation_report,
        status=status
    )

    return {
        "dataset_id": dataset_id,
        "filename": filename,
        "profile_report": profile_report,
        "cleaning_report": cleaning_report,
        "validation_report": validation_report,
        "status": status,
        "cleaned_dataframe": cleaned_df
    }
