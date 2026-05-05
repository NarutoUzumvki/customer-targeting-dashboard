def classify_customers(df, avg_spending, churn_days=90):
    def classify(row):
        if row['total_spending'] > avg_spending and row['recency_days'] <= 30:
            return "High Value Active"
        elif row['recency_days'] > churn_days:
            return "Churn Risk"
        elif row['total_spending'] < avg_spending:
            return "Low Value"
        return "Regular"

    df['category'] = df.apply(classify, axis=1)
    return df


def assign_actions(df):
    def action(row):
        if row['category'] == "High Value Active":
            return "Give 20% Discount"
        elif row['category'] == "Churn Risk":
            return "Send Reactivation Email"
        elif row['category'] == "Low Value":
            return "Upsell Products"
        return "No Action"

    df['action'] = df.apply(action, axis=1)
    return df


# 🔥 NEW: Explainability
def generate_reason(df, avg_spending, churn_days):
    def reason(row):
        if row['category'] == "High Value Active":
            return f"Spending ({row['total_spending']}) > avg ({round(avg_spending,2)}) and recent activity ({row['recency_days']} days)"
        elif row['category'] == "Churn Risk":
            return f"No recent activity for {row['recency_days']} days (> {churn_days})"
        elif row['category'] == "Low Value":
            return f"Spending ({row['total_spending']}) below average ({round(avg_spending,2)})"
        return "Normal customer behavior"

    df['reason'] = df.apply(reason, axis=1)
    return df


def add_priority_score(df):
    df['priority_score'] = (
        df['total_spending'] * 0.5 +
        df['total_orders'] * 0.3 -
        df['recency_days'] * 0.2
    ).round(2)
    return df