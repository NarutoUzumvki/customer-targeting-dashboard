
import pandas as pd


def clean_dataframe(
    df,
    remove_duplicates=True,
    strip_whitespace=True
):
    """
    Clean a Pandas DataFrame without modifying
    the original dataset.

    Currently supports:
    1. Duplicate row removal
    2. Whitespace removal from text columns
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Expected a Pandas DataFrame")

    # Work on a separate copy
    cleaned_df = df.copy(deep=True)

    cleaning_report = {
        "original_rows": len(cleaned_df),
        "original_columns": len(cleaned_df.columns),
        "duplicates_removed": 0,
        "whitespace_cleaned_columns": []
    }

    # Step 1: Remove duplicate rows
    if remove_duplicates:

        before = len(cleaned_df)

        cleaned_df = cleaned_df.drop_duplicates()

        after = len(cleaned_df)

        cleaning_report["duplicates_removed"] = (
            before - after
        )

    # Step 2: Remove unnecessary whitespace
    if strip_whitespace:

        for column in cleaned_df.columns:

            if (
                pd.api.types.is_object_dtype(cleaned_df[column])
                or pd.api.types.is_string_dtype(cleaned_df[column])
            ):

                cleaned_df[column] = cleaned_df[column].map(
                    lambda value: (
                        value.strip()
                        if isinstance(value, str)
                        else value
                    )
                )

                cleaning_report[
                    "whitespace_cleaned_columns"
                ].append(str(column))

    cleaning_report["cleaned_rows"] = len(cleaned_df)
    cleaning_report["cleaned_columns"] = len(cleaned_df.columns)

    return cleaned_df, cleaning_report
