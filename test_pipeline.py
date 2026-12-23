
import os
import pandas as pd

from app.data_intelligence.pipeline import process_dataset


def test_pipeline():

    print("\nSETTING UP SAMPLE DATASET")

    sample_data = {
        "customer_id": [1, 2, 3, 4, 5],
        "customer_name": [
            "  john doe ",
            "JANE SMITH",
            " alex brown ",
            "MIKE JONES",
            "sara white"
        ],
        "age": [25, 30, 35, 40, 45],
        "spending": [1000, 2000, 1500, 3000, 2500]
    }

    df = pd.DataFrame(sample_data)

    test_file = "pipeline_test.csv"
    df.to_csv(test_file, index=False)

    print("PASSED: Sample CSV created")

    print("\nRUNNING COMPLETE DATA PIPELINE")

    result = process_dataset(
        file_path=test_file,
        cleaning_options={
            "standardize_text": True
        }
    )

    assert result["dataset_id"] is not None
    assert result["status"] == "completed"
    assert result["profile_report"]["dataset_summary"]["total_rows"] == 5
    assert result["cleaning_report"]["cleaned_rows"] == 5
    assert result["validation_report"]["is_valid"] is True

    print("PASSED: Dataset profiling")
    print("PASSED: Data cleaning")
    print("PASSED: Data validation")
    print("PASSED: MySQL metadata storage")

    print("\nDATASET ID:", result["dataset_id"])
    print("STATUS:", result["status"])

    print("\nCLEANED DATA:")
    print(result["cleaned_dataframe"])

    os.remove(test_file)

    print("\nALL PIPELINE TESTS PASSED!")


if __name__ == "__main__":
    test_pipeline()
