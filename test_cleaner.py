
import pandas as pd

from app.data_intelligence.cleaner import clean_dataframe


data = {
    "customer": [
        " Amit ",
        "Priya",
        " Amit ",
        "Rahul "
    ],
    "city": [
        " Delhi",
        "Mumbai ",
        " Delhi",
        "Pune"
    ],
    "amount": [
        2500,
        1800,
        2500,
        900
    ]
}

df = pd.DataFrame(data)

# Keep a copy to verify the original is unchanged
original_df = df.copy(deep=True)

cleaned_df, report = clean_dataframe(df)

print("\nORIGINAL DATA")
print(df)

print("\nCLEANED DATA")
print(cleaned_df)

print("\nCLEANING REPORT")
print(report)

# Verify cleaning
assert len(cleaned_df) == 3
assert report["duplicates_removed"] == 1
assert df.equals(original_df)

print("\nALL CLEANING TESTS PASSED!")




