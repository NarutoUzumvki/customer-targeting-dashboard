from app.db import fetch_customer_metrics, fetch_avg_spending
from app.logic import (
    classify_customers,
    assign_actions,
    generate_reason,
    add_priority_score
)

def generate_recommendations(churn_days=90):
    df = fetch_customer_metrics()
    avg_spending = fetch_avg_spending()

    df = classify_customers(df, avg_spending, churn_days)
    df = assign_actions(df)
    df = generate_reason(df, avg_spending, churn_days)
    df = add_priority_score(df)

    df = df.sort_values(by='priority_score', ascending=False)

    return df[['customer_id', 'category', 'action', 'priority_score', 'reason']]


