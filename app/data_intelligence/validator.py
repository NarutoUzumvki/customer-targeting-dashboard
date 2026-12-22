
import pandas as pd


def validate_dataframe(df, rules=None):
    """
    Validate a Pandas DataFrame without modifying it.

    Checks:
    1. Empty dataset
    2. Empty column names
    3. Duplicate column names
    4. Missing values
    5. Duplicate rows
    6. Custom validation rules
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Expected a Pandas DataFrame")

    report = {
        "is_valid": True,
        "total_checks": 0,
        "passed_checks": 0,
        "failed_checks": 0,
        "issues": []
    }

    def add_check(name, passed, message=None):
        report["total_checks"] += 1

        if passed:
            report["passed_checks"] += 1
        else:
            report["failed_checks"] += 1
            report["issues"].append({
                "check": name,
                "message": message
            })

    # CHECK 1: Dataset should not be empty
    add_check(
        "dataset_not_empty",
        not df.empty,
        "Dataset contains no rows."
    )

    # CHECK 2: Column names should not be empty
    empty_columns = [
        str(column)
        for column in df.columns
        if not str(column).strip()
    ]

    add_check(
        "valid_column_names",
        len(empty_columns) == 0,
        f"Empty column names found: {empty_columns}"
    )

    # CHECK 3: Duplicate column names
    duplicate_columns = [
        str(column)
        for column in df.columns[df.columns.duplicated()]
    ]

    add_check(
        "unique_column_names",
        len(duplicate_columns) == 0,
        f"Duplicate column names found: {duplicate_columns}"
    )

    # CHECK 4: Missing values
    missing_columns = {
        str(column): int(count)
        for column, count in df.isna().sum().items()
        if count > 0
    }

    add_check(
        "no_missing_values",
        len(missing_columns) == 0,
        f"Missing values found: {missing_columns}"
    )

    # CHECK 5: Duplicate rows
    duplicate_count = int(df.duplicated().sum())

    add_check(
        "no_duplicate_rows",
        duplicate_count == 0,
        f"Found {duplicate_count} duplicate rows."
    )

    # CHECK 6: Custom validation rules
    if rules:

        for column, column_rules in rules.items():

            if column not in df.columns:
                add_check(
                    f"column_exists:{column}",
                    False,
                    f"Required column '{column}' is missing."
                )
                continue

            # Data type check
            if "type" in column_rules:

                expected_type = column_rules["type"]

                if expected_type == "numeric":
                    passed = pd.api.types.is_numeric_dtype(
                        df[column]
                    )

                elif expected_type == "string":
                    passed = (
                        pd.api.types.is_string_dtype(df[column])
                        or pd.api.types.is_object_dtype(df[column])
                    )

                else:
                    raise ValueError(
                        f"Unsupported validation type: {expected_type}"
                    )

                add_check(
                    f"type:{column}",
                    passed,
                    f"Column '{column}' must have type '{expected_type}'."
                )

            # Minimum value check
            if "min" in column_rules:

                passed = (
                    pd.api.types.is_numeric_dtype(df[column])
                    and df[column].dropna().ge(
                        column_rules["min"]
                    ).all()
                )

                add_check(
                    f"min:{column}",
                    passed,
                    f"Column '{column}' contains values below "
                    f"{column_rules['min']} or is not numeric."
                )

            # Maximum value check
            if "max" in column_rules:

                passed = (
                    pd.api.types.is_numeric_dtype(df[column])
                    and df[column].dropna().le(
                        column_rules["max"]
                    ).all()
                )

                add_check(
                    f"max:{column}",
                    passed,
                    f"Column '{column}' contains values above "
                    f"{column_rules['max']} or is not numeric."
                )

            # Unique value check
            if column_rules.get("unique") is True:

                passed = df[column].is_unique

                add_check(
                    f"unique:{column}",
                    passed,
                    f"Column '{column}' contains duplicate values."
                )

    report["is_valid"] = report["failed_checks"] == 0

    return report
