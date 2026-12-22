
import pandas as pd

from app.data_intelligence.validator import validate_dataframe


# TEST 1: Unique column validation

df = pd.DataFrame({
    "customer_id": [101, 102, 102],
    "customer": ["Amit", "Priya", "Rahul"]
})

rules = {
    "customer_id": {
        "unique": True
    }
}

report = validate_dataframe(df, rules)

assert report["is_valid"] is False
assert any(
    issue["check"] == "unique:customer_id"
    for issue in report["issues"]
)

print("TEST 1 PASSED: Duplicate IDs detected")


# TEST 2: Missing required column

df = pd.DataFrame({
    "customer": ["Amit", "Priya"],
    "age": [24, 27]
})

rules = {
    "salary": {
        "type": "numeric"
    }
}

report = validate_dataframe(df, rules)

assert report["is_valid"] is False
assert any(
    issue["check"] == "column_exists:salary"
    for issue in report["issues"]
)

print("TEST 2 PASSED: Missing column detected")


# TEST 3: Incorrect data type

df = pd.DataFrame({
    "customer": ["Amit", "Priya"],
    "age": ["twenty-four", "twenty-seven"]
})

rules = {
    "age": {
        "type": "numeric"
    }
}

report = validate_dataframe(df, rules)

assert report["is_valid"] is False
assert any(
    issue["check"] == "type:age"
    for issue in report["issues"]
)

print("TEST 3 PASSED: Incorrect data type detected")


print("\nALL CUSTOM VALIDATION TESTS PASSED!")
