import mysql.connector
from faker import Faker
import random
from datetime import datetime, timedelta
from app.config import DB_CONFIG

fake = Faker()


def get_connection():
    return mysql.connector.connect(**DB_CONFIG)


def reset_tables(cursor):
    cursor.execute("SET FOREIGN_KEY_CHECKS = 0;")
    cursor.execute("DELETE FROM orders;")
    cursor.execute("DELETE FROM customers;")
    cursor.execute("SET FOREIGN_KEY_CHECKS = 1;")


def generate_customers(n=1000):
    customers = []
    for i in range(1, n + 1):
        name = fake.name()
        signup = fake.date_between(start_date='-2y', end_date='today')
        customers.append((i, name, signup))
    return customers


def generate_orders(customers):
    orders = []
    order_id = 1

    for customer in customers:
        customer_id = customer[0]

        # Decide user type
        user_type = random.choice(["high", "medium", "low", "churn"])

        if user_type == "high":
            num_orders = random.randint(5, 15)
            amount_range = (2000, 8000)
            recent_days = 30

        elif user_type == "medium":
            num_orders = random.randint(3, 7)
            amount_range = (1000, 3000)
            recent_days = 60

        elif user_type == "low":
            num_orders = random.randint(1, 3)
            amount_range = (100, 800)
            recent_days = 30

        else:  # churn
            num_orders = random.randint(1, 4)
            amount_range = (500, 2000)
            recent_days = 180

        for _ in range(num_orders):
            days_ago = random.randint(1, recent_days)
            order_date = datetime.today() - timedelta(days=days_ago)
            amount = random.randint(*amount_range)

            orders.append((order_id, customer_id, order_date, amount))
            order_id += 1

    return orders


def insert_data(cursor, customers, orders):
    print("👤 Inserting customers...")
    cursor.executemany(
        "INSERT INTO customers (customer_id, customer_name, signup_date) VALUES (%s, %s, %s)",
        customers
    )

    print("🛒 Inserting orders...")
    cursor.executemany(
        "INSERT INTO orders (order_id, customer_id, order_date, amount) VALUES (%s, %s, %s, %s)",
        orders
    )


def main():
    try:
        conn = get_connection()
        cursor = conn.cursor()

        print("🔄 Resetting tables...")
        reset_tables(cursor)

        print("⚙ Generating customers...")
        customers = generate_customers(1000)

        print("⚙ Generating orders...")
        orders = generate_orders(customers)

        insert_data(cursor, customers, orders)

        conn.commit()

        print(f"✅ Done! Inserted {len(customers)} customers and {len(orders)} orders.")

    except Exception as e:
        print("❌ Error:", e)

    finally:
        conn.close()


if __name__ == "__main__":
    main()