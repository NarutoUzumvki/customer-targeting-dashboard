
from app.data_intelligence.database import (
    save_dataset_metadata,
    get_dataset_by_id,
    get_all_datasets
)


def test_database_operations():

    profile_report = {
        "dataset_summary": {
            "total_rows": 100,
            "total_columns": 4,
            "duplicate_rows": 2,
            "missing_cells": 5,
            "missing_percentage": 1.25,
            "memory_usage_bytes": 4096
        },
        "columns": {
            "customer_id": {
                "data_type": "int64",
                "unique_values": 100
            }
        }
    }

    cleaning_report = {
        "original_rows": 100,
        "cleaned_rows": 98,
        "duplicates_removed": 2
    }

    validation_report = {
        "is_valid": True,
        "total_checks": 5,
        "passed_checks": 5,
        "failed_checks": 0,
        "issues": []
    }

    print("\nTEST 1: Saving dataset metadata")

    dataset_id = save_dataset_metadata(
        filename="test_customers.csv",
        file_type="csv",
        file_size=4096,
        profile_report=profile_report,
        cleaning_report=cleaning_report,
        validation_report=validation_report,
        status="completed"
    )

    assert dataset_id is not None
    print("PASSED: Dataset metadata saved. ID:", dataset_id)

    print("\nTEST 2: Retrieving dataset by ID")

    dataset = get_dataset_by_id(dataset_id)

    assert dataset is not None
    assert dataset["filename"] == "test_customers.csv"
    assert dataset["total_rows"] == 100
    assert dataset["total_columns"] == 4
    assert dataset["profile_summary"]["dataset_summary"]["total_rows"] == 100
    assert dataset["cleaning_report"]["duplicates_removed"] == 2
    assert dataset["validation_report"]["is_valid"] is True

    print("PASSED: Dataset retrieved successfully")

    print("\nTEST 3: Retrieving all datasets")

    datasets = get_all_datasets()

    assert isinstance(datasets, list)
    assert any(item["id"] == dataset_id for item in datasets)

    print("PASSED: All datasets retrieved successfully")

    print("\nALL DATABASE TESTS PASSED!")


if __name__ == "__main__":
    test_database_operations()
