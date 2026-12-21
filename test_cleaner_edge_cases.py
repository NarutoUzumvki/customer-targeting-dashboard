
import pandas as pd

from app.data_intelligence.cleaner import clean_dataframe


# =====================================
# TEST 1: Invalid data type conversion
# =====================================

print("\n========== TEST 1: INVALID CONVERSION ==========")

data = {
    "customer": ["Amit", "Priya", "Rahul"],
    "age": ["24", "twenty", "30"]
}

df = pd.DataFrame(data)

cleaned_df, report = clean_dataframe(
    df,
    remove_duplicates=False,
    convert_types={
        "age": "int"
    }
)

print(cleaned_df)
print(report["type_conversions"])

assert report["type_conversions"]["age"]["status"] == "failed"

# Original column should remain unchanged
assert cleaned_df["age"].tolist() == [
    "24", "twenty", "30"
]

print("INVALID CONVERSION TEST PASSED!")


# =====================================
# TEST 2: Custom missing value replacement
# =====================================

print("\n========== TEST 2: CUSTOM REPLACEMENT ==========")

data = {
    "customer": ["Amit", "Priya", "Rahul"],
    "city": ["Delhi", None, "Mumbai"]
}

df = pd.DataFrame(data)

cleaned_df, report = clean_dataframe(
    df,
    remove_duplicates=False,
    missing_strategy={
        "city": "Unknown"
    }
)

print(cleaned_df)
print(report["missing_values_filled"])

assert cleaned_df["city"].isna().sum() == 0
assert cleaned_df.loc[1, "city"] == "Unknown"

print("CUSTOM REPLACEMENT TEST PASSED!")


# =====================================
# TEST 3: Remove rows with missing values
# =====================================

print("\n========== TEST 3: DROP MISSING ROWS ==========")

data = {
    "customer": ["Amit", "Priya", "Rahul", "Neha"],
    "age": [24, None, 30, 26],
    "city": ["Delhi", "Mumbai", None, "Pune"]
}

df = pd.DataFrame(data)

cleaned_df, report = clean_dataframe(
    df,
    remove_duplicates=False,
    drop_missing_rows=True
)

print(cleaned_df)
print(report)

assert len(cleaned_df) == 2
assert cleaned_df.isna().sum().sum() == 0
assert report["missing_rows_removed"] == 2

print("DROP MISSING ROWS TEST PASSED!")


# =====================================
# FINAL RESULT
# =====================================

print("\nALL EDGE-CASE TESTS PASSED!")
