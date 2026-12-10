import sqlite3

def connect_db():
    return sqlite3.connect("order_management.db")


def create_purchase_order_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS purchase_orders (
        po_id INTEGER PRIMARY KEY,
        order_id INTEGER,
        po_date TEXT,
        po_status TEXT
    )
    """)

    conn.commit()
    conn.close()


def add_purchase_order():
    create_purchase_order_table()

    conn = connect_db()
    cursor = conn.cursor()

    po_id = int(input("Enter Purchase Order ID: "))
    order_id = int(input("Enter Order ID: "))
    po_date = input("Enter PO Date (YYYY-MM-DD): ")

    cursor.execute("""
    INSERT INTO purchase_orders
    VALUES (?, ?, ?, ?)
    """, (po_id, order_id, po_date, "Pending"))

    conn.commit()
    conn.close()

    print("Purchase Order added successfully!")


def view_purchase_orders():
    create_purchase_order_table()

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM purchase_orders")

    print("\n--- PURCHASE ORDER REPORT ---")

    for row in cursor.fetchall():
        print(row)

    conn.close()


def update_purchase_order():
    create_purchase_order_table()

    conn = connect_db()
    cursor = conn.cursor()

    po_id = int(input("Enter Purchase Order ID: "))
    status = input("Enter New PO Status: ")

    cursor.execute("""
    UPDATE purchase_orders
    SET po_status = ?
    WHERE po_id = ?
    """, (status, po_id))

    conn.commit()

    if cursor.rowcount > 0:
        print("Purchase Order updated successfully!")
    else:
        print("Purchase Order not found.")

    conn.close()
  
