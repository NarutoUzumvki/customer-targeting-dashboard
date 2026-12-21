
import pandas as pd

from app.data_intelligence.cleaner import clean_dataframe


data = {
    "customer": ["Amit", "Priya", "Rahul", "Neha"],
    "age": [24, None, 30, 26],
    "salary": [25000, 30000, None, 35000],
    "city": ["Delhi", "Mumbai", None, "Delhi"]
}

df = pd.DataFrame(data)

original_df = df.copy(deep=True)


# Choose a different strategy for each column
cleaned_df, report = clean_dataframe(
    df,
    remove_duplicates=False,
    strip_whitespace=False,
    missing_strategy={
        "age": "median",
        "salary": "mean",
        "city": "mode"
    }
)


print("\nORIGINAL DATA")
print(df)

print("\nCLEANED DATA")
print(cleaned_df)

print("\nCLEANING REPORT")
print(report)


# Verify the results
assert cleaned_df["age"].isna().sum() == 0
assert cleaned_df["salary"].isna().sum() == 0
assert cleaned_df["city"].isna().sum() == 0

assert df.equals(original_df)

print("\nALL MISSING VALUE TESTS PASSED!")
