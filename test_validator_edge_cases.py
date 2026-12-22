
import pandas as pd

from app.data_intelligence.validator import validate_dataframe


# TEST 1: Empty DataFrame

df = pd.DataFrame()

report = validate_dataframe(df)

assert report["is_valid"] is False
assert any(
    issue["check"] == "dataset_not_empty"
    for issue in report["issues"]
)

print("TEST 1 PASSED: Empty dataset detected")


# TEST 2: Duplicate complete records

df = pd.DataFrame({
    "customer": ["Amit", "Priya", "Amit"],
    "age": [24, 27, 24]
})

report = validate_dataframe(df)

assert report["is_valid"] is False
assert any(
    issue["check"] == "no_duplicate_rows"
    for issue in report["issues"]
)

print("TEST 2 PASSED: Duplicate records detected")


# TEST 3: Original DataFrame remains unchanged

df = pd.DataFrame({
    "customer": ["Amit", "Priya"],
    "age": [24, 27]
})

original_df = df.copy(deep=True)

rules = {
    "age": {
        "type": "numeric",
        "min": 18,
        "max": 100,
        "unique": True
    }
}

report = validate_dataframe(df, rules)

assert report["is_valid"] is True
assert df.equals(original_df)

print("TEST 3 PASSED: Original DataFrame unchanged")


# TEST 4: Invalid input should raise TypeError

try:
    validate_dataframe(["Amit", "Priya"])
    assert False, "Expected TypeError was not raised"

except TypeError:
    print("TEST 4 PASSED: Invalid input rejected")


print("\nALL VALIDATOR EDGE-CASE TESTS PASSED!")
