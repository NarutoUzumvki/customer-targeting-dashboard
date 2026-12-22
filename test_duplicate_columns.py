
import pandas as pd

from app.data_intelligence.validator import validate_dataframe


df = pd.DataFrame(
    [[101, 102, "Amit"]],
    columns=["customer_id", "customer_id", "customer"]
)

report = validate_dataframe(df)

print("\nDUPLICATE COLUMN TEST")
print("---------------------")
print(report)

assert report["is_valid"] is False

assert any(
    issue["check"] == "unique_column_names"
    for issue in report["issues"]
)

print("\nDUPLICATE COLUMN TEST PASSED!")
