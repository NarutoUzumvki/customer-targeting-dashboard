
import pandas as pd
from app.data_intelligence.profiler import profile_file


# Sample dataset
data = {
    "customer": ["Amit", "Priya", "Rahul"],
    "age": [24, None, 30],
    "amount": [2500, 1800, 900]
}

df = pd.DataFrame(data)


# Create sample CSV and Excel files
df.to_csv("sample.csv", index=False)
df.to_excel("sample.xlsx", index=False)


# Test CSV loading
csv_report = profile_file("sample.csv")

print("\n========== CSV TEST ==========")
print(csv_report["dataset_summary"])


# Test Excel loading
excel_report = profile_file("sample.xlsx")

print("\n========== EXCEL TEST ==========")
print(excel_report["dataset_summary"])


# Verify both formats
assert csv_report["dataset_summary"]["total_rows"] == 3
assert excel_report["dataset_summary"]["total_rows"] == 3

assert csv_report["dataset_summary"]["missing_cells"] == 1
assert excel_report["dataset_summary"]["missing_cells"] == 1

print("\nBoth CSV and Excel tests passed successfully!")
