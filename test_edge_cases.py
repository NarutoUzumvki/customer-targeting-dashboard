import pandas as pd
from app.data_intelligence.profiler import profile_dataframe


# Test dataset with different edge cases
data = {
    "empty_column": [None, None, None, None],
    "constant_column": ["Delhi", "Delhi", "Delhi", "Delhi"],
    "normal_column": [10, 20, None, 40],
    "duplicate_column": ["A", "B", "A", "C"]
}

df = pd.DataFrame(data)

report = profile_dataframe(df)

print("\nDATASET SUMMARY")
print(report["dataset_summary"])

print("\nCOLUMN ANALYSIS")

for column, details in report["columns"].items():
    print(f"\n{column}")
    print("Missing:", details["missing_values"])
    print("Unique:", details["unique_values"])
    print("Empty:", details["is_empty"])
    print("Constant:", details["is_constant"])