import sqlite3

# Connect to database
connection = sqlite3.connect("order_management.db")
cursor = connection.cursor()

# Create customers table
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    customer_name TEXT,
    email TEXT,
    city TEXT
)
""")

# Create orders table
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date TEXT,
    order_status TEXT,
    total_amount REAL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
)
""")

# Insert sample customer
cursor.execute("""
INSERT OR IGNORE INTO customers
VALUES (1, 'Rahul Kumar', 'rahul@gmail.com', 'Chennai')
""")

# Insert sample order
cursor.execute("""
INSERT OR IGNORE INTO orders
VALUES (101, 1, '2026-12-10', 'Processing', 25000)
""")

connection.commit()

# Display order report
cursor.execute("""
SELECT orders.order_id,
       customers.customer_name,
       orders.order_status,
       orders.total_amount
FROM orders
JOIN customers
ON orders.customer_id = customers.customer_id
""")

print("ORDER MANAGEMENT REPORT")
print("-----------------------")

for order in cursor.fetchall():
    print(order)

connection.close()
