
import pandas as pd

from app.data_intelligence.validator import validate_dataframe


df = pd.DataFrame({
    "customer": ["Amit", "Priya", "Rahul"],
    "age": [24, 27, 150],
    "salary": [30000, 40000, 35000]
})

rules = {
    "age": {
        "type": "numeric",
        "min": 18,
        "max": 100
    },
    "salary": {
        "type": "numeric",
        "min": 0
    }
}

report = validate_dataframe(df, rules)

print("\nVALIDATION REPORT")
print("-----------------")

for key, value in report.items():
    print(f"{key}: {value}")

assert report["is_valid"] is False
assert report["failed_checks"] == 1

print("\nBASIC VALIDATION TEST PASSED!")
