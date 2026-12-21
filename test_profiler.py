
import pandas as pd
import json

from app.data_intelligence.profiler import profile_dataframe


data = {
    "customer_name": [
        "Amit", "Priya", "Amit", "Rahul", None
    ],
    "age": [
        24, None, 24, -5, 30
    ],
    "purchase_amount": [
        2500, 1800, 2500, 900, 1200
    ],
    "city": [
        "Delhi", "Mumbai", "Delhi", "Pune", None
    ]
}

df = pd.DataFrame(data)

report = profile_dataframe(df)

print(json.dumps(report, indent=4))
