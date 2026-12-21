
import pandas as pd

from app.data_intelligence.cleaner import clean_dataframe


# Sample dataset with inconsistent data
data = {
    "customer": [
        " AMIT ",
        "priya",
        "RAHUL",
        "neha"
    ],

    "age": [
        "24",
        "28",
        "30",
        "26"
    ],

    "salary": [
        "25000.50",
        "30000.00",
        "28000.75",
        "35000.00"
    ]
}


df = pd.DataFrame(data)

# Preserve original dataset
original_df = df.copy(deep=True)


# Apply cleaning operations
cleaned_df, report = clean_dataframe(
    df,

    remove_duplicates=False,

    strip_whitespace=True,

    convert_types={
        "age": "int",
        "salary": "float"
    },

    standardize_text=True
)


# Display results
print("\n========== ORIGINAL DATA ==========")
print(df)

print("\n========== CLEANED DATA ==========")
print(cleaned_df)

print("\n========== DATA TYPES ==========")
print(cleaned_df.dtypes)

print("\n========== CLEANING REPORT ==========")
print(report)


# Verify data type conversions
assert cleaned_df["age"].dtype.name == "Int64"

assert cleaned_df["salary"].dtype == "float64"


# Verify text standardization
assert cleaned_df["customer"].tolist() == [
    "Amit",
    "Priya",
    "Rahul",
    "Neha"
]


# Verify numerical values
assert cleaned_df["age"].tolist() == [24, 28, 30, 26]


# Verify original dataset remains unchanged
assert df.equals(original_df)


print("\nALL STANDARDIZATION TESTS PASSED!")
