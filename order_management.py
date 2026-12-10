
import sqlite3

def connect_db():
    return sqlite3.connect("order_management.db")


def add_order():
    conn = connect_db()
    cursor = conn.cursor()

    print("\n--- Add Customer Order ---")

    customer_id = int(input("Enter Customer ID: "))
    order_id = int(input("Enter Order ID: "))
    order_date = input("Enter Order Date (YYYY-MM-DD): ")
    amount = float(input("Enter Order Amount: "))

    cursor.execute("""
        INSERT INTO orders
        (order_id, customer_id, order_date, order_status, total_amount)
        VALUES (?, ?, ?, ?, ?)
    """, (order_id, customer_id, order_date, "Pending", amount))

    conn.commit()
    conn.close()

    print("Order added successfully!")


def view_orders():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT order_id, customer_id, order_date,
               order_status, total_amount
        FROM orders
    """)

    for order in cursor.fetchall():
        print(order)

    conn.close()


def update_order_status():
    conn = connect_db()
    cursor = conn.cursor()

    order_id = int(input("Enter Order ID: "))
    status = input("Enter New Status: ")

    cursor.execute("""
        UPDATE orders
        SET order_status = ?
        WHERE order_id = ?
    """, (status, order_id))

    conn.commit()

    print("Order status updated!" if cursor.rowcount > 0
          else "Order not found.")

    conn.close()
  
