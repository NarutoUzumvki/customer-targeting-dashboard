
import pandas as pd


def clean_dataframe(
    df,
    remove_duplicates=True,
    strip_whitespace=True,
    missing_strategy=None,
    drop_missing_rows=False,
    convert_types=None,
    standardize_text=False
):
    """
    Clean a Pandas DataFrame without modifying
    the original dataset.

    Features:
    1. Duplicate row removal
    2. Whitespace removal
    3. Missing-value handling
    4. Dropping rows with missing values
    5. Data type conversion
    6. Text capitalization standardization
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Expected a Pandas DataFrame")

    # Create a separate copy
    cleaned_df = df.copy(deep=True)

    cleaning_report = {
        "original_rows": len(cleaned_df),
        "original_columns": len(cleaned_df.columns),
        "duplicates_removed": 0,
        "whitespace_cleaned_columns": [],
        "missing_values_filled": {},
        "missing_rows_removed": 0,
        "type_conversions": {},
        "text_standardized_columns": []
    }

    # STEP 1: Remove duplicate rows
    if remove_duplicates:

        before = len(cleaned_df)

        cleaned_df = cleaned_df.drop_duplicates()

        cleaning_report["duplicates_removed"] = (
            before - len(cleaned_df)
        )

    # STEP 2: Remove unnecessary whitespace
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

    # STEP 3: Handle missing values
    if missing_strategy:

        for column, strategy in missing_strategy.items():

            if column not in cleaned_df.columns:
                raise ValueError(
                    f"Column '{column}' does not exist"
                )

            missing_before = int(
                cleaned_df[column].isna().sum()
            )

            if missing_before == 0:
                continue

            # Mean replacement
            if strategy == "mean":

                if not pd.api.types.is_numeric_dtype(
                    cleaned_df[column]
                ):
                    raise TypeError(
                        f"Mean requires a numerical column: {column}"
                    )

                fill_value = cleaned_df[column].mean()

            # Median replacement
            elif strategy == "median":

                if not pd.api.types.is_numeric_dtype(
                    cleaned_df[column]
                ):
                    raise TypeError(
                        f"Median requires a numerical column: {column}"
                    )

                fill_value = cleaned_df[column].median()

            # Mode replacement
            elif strategy == "mode":

                modes = cleaned_df[column].mode()

                if modes.empty:
                    raise ValueError(
                        f"Cannot calculate mode for column: {column}"
                    )

                fill_value = modes.iloc[0]

            # Custom replacement
            else:
                fill_value = strategy

            if pd.isna(fill_value):
                raise ValueError(
                    f"Could not determine a valid replacement "
                    f"value for column: {column}"
                )

            cleaned_df[column] = cleaned_df[column].fillna(
                fill_value
            )

            cleaning_report[
                "missing_values_filled"
            ][str(column)] = {
                "strategy": str(strategy),
                "values_filled": missing_before
            }

    # STEP 4: Optionally remove rows with remaining missing values
    if drop_missing_rows:

        before = len(cleaned_df)

        cleaned_df = cleaned_df.dropna()

        cleaning_report["missing_rows_removed"] = (
            before - len(cleaned_df)
        )

    # STEP 5: Convert column data types
    if convert_types:

        for column, target_type in convert_types.items():

            if column not in cleaned_df.columns:
                raise ValueError(
                    f"Column '{column}' does not exist"
                )

            original_type = str(cleaned_df[column].dtype)

            try:

                if target_type == "int":

                    converted = pd.to_numeric(
                        cleaned_df[column],
                        errors="raise"
                    ).astype("Int64")

                elif target_type == "float":

                    converted = pd.to_numeric(
                        cleaned_df[column],
                        errors="raise"
                    ).astype(float)

                elif target_type == "datetime":

                    converted = pd.to_datetime(
                        cleaned_df[column],
                        errors="raise"
                    )

                elif target_type == "string":

                    converted = cleaned_df[column].astype(
                        "string"
                    )

                else:
                    raise ValueError(
                        f"Unsupported target type: {target_type}"
                    )

                cleaned_df[column] = converted

                cleaning_report[
                    "type_conversions"
                ][str(column)] = {
                    "from": original_type,
                    "to": str(converted.dtype),
                    "status": "success"
                }

            except (ValueError, TypeError) as error:

                cleaning_report[
                    "type_conversions"
                ][str(column)] = {
                    "from": original_type,
                    "to": target_type,
                    "status": "failed",
                    "reason": str(error)
                }

    # STEP 6: Standardize text capitalization
    if standardize_text:

        for column in cleaned_df.columns:

            if (
                pd.api.types.is_object_dtype(cleaned_df[column])
                or pd.api.types.is_string_dtype(cleaned_df[column])
            ):

                cleaned_df[column] = cleaned_df[column].map(
                    lambda value: (
                        value.title()
                        if isinstance(value, str)
                        else value
                    )
                )

                cleaning_report[
                    "text_standardized_columns"
                ].append(str(column))

    # STEP 7: Final cleaning summary
    cleaning_report["cleaned_rows"] = len(cleaned_df)
    cleaning_report["cleaned_columns"] = len(cleaned_df.columns)

    return cleaned_df, cleaning_report
