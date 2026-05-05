import pandas as pd
import mysql.connector
from app.config import DB_CONFIG

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)

def fetch_customer_metrics():
    query = """
    SELECT 
        customer_id,
        SUM(amount) AS total_spending,
        COUNT(order_id) AS total_orders,
        MAX(order_date) AS last_order_date,
        DATEDIFF(CURDATE(), MAX(order_date)) AS recency_days
    FROM orders
    GROUP BY customer_id
    """
    conn = get_connection()
    df = pd.read_sql(query, conn)
    conn.close()
    return df

def fetch_avg_spending():
    query = """
    SELECT AVG(total_spending) AS avg_spending
    FROM (
        SELECT customer_id, SUM(amount) AS total_spending
        FROM orders
        GROUP BY customer_id
    ) t
    """
    conn = get_connection()
    avg = pd.read_sql(query, conn)['avg_spending'][0]
    conn.close()
    return avg