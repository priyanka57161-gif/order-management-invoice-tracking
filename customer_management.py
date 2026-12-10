
import sqlite3

def connect_db():
    return sqlite3.connect("order_management.db")


def add_customer():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        customer_id INTEGER PRIMARY KEY,
        customer_name TEXT,
        email TEXT,
        city TEXT
    )
    """)

    customer_id = int(input("Enter Customer ID: "))
    name = input("Enter Customer Name: ")
    email = input("Enter Email: ")
    city = input("Enter City: ")

    cursor.execute("""
    INSERT INTO customers
    VALUES (?, ?, ?, ?)
    """, (customer_id, name, email, city))

    conn.commit()
    conn.close()

    print("Customer added successfully!")


def view_customers():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM customers")

    print("\n--- CUSTOMER DETAILS ---")

    for customer in cursor.fetchall():
        print(customer)

    conn.close()
  
