import sqlite3

def connect_db():
    return sqlite3.connect("order_management.db")


def create_logistics_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS logistics (
        logistics_id INTEGER PRIMARY KEY,
        order_id INTEGER,
        transport_mode TEXT,
        freight_cost REAL,
        delivery_status TEXT
    )
    """)

    conn.commit()
    conn.close()


def add_logistics():
    create_logistics_table()

    conn = connect_db()
    cursor = conn.cursor()

    logistics_id = int(input("Enter Logistics ID: "))
    order_id = int(input("Enter Order ID: "))
    mode = input("Enter Transport Mode: ")
    cost = float(input("Enter Freight Cost: "))

    cursor.execute("""
    INSERT INTO logistics
    VALUES (?, ?, ?, ?, ?)
    """, (logistics_id, order_id, mode, cost, "In Transit"))

    conn.commit()
    conn.close()

    print("Logistics details added successfully!")


def view_logistics():
    create_logistics_table()

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM logistics")

    print("\n--- LOGISTICS REPORT ---")

    for row in cursor.fetchall():
        print(row)

    conn.close()


def update_delivery_status():
    create_logistics_table()

    conn = connect_db()
    cursor = conn.cursor()

    logistics_id = int(input("Enter Logistics ID: "))
    status = input("Enter Delivery Status: ")

    cursor.execute("""
    UPDATE logistics
    SET delivery_status = ?
    WHERE logistics_id = ?
    """, (status, logistics_id))

    conn.commit()

    if cursor.rowcount > 0:
        print("Delivery status updated!")
    else:
        print("Logistics record not found.")

    conn.close()
  
