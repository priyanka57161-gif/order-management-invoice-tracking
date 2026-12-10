import sqlite3

def connect_db():
    return sqlite3.connect("order_management.db")


def create_receipt_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS goods_receipts (
        receipt_id INTEGER PRIMARY KEY,
        order_id INTEGER,
        received_date TEXT,
        received_quantity INTEGER
    )
    """)

    conn.commit()
    conn.close()


def add_goods_receipt():
    create_receipt_table()

    conn = connect_db()
    cursor = conn.cursor()

    receipt_id = int(input("Enter Receipt ID: "))
    order_id = int(input("Enter Order ID: "))
    received_date = input("Enter Received Date (YYYY-MM-DD): ")
    quantity = int(input("Enter Received Quantity: "))

    cursor.execute("""
    INSERT INTO goods_receipts
    VALUES (?, ?, ?, ?)
    """, (receipt_id, order_id, received_date, quantity))

    conn.commit()
    conn.close()

    print("Goods receipt recorded successfully!")


def view_goods_receipts():
    create_receipt_table()

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM goods_receipts")

    print("\n--- GOODS RECEIPT REPORT ---")

    for row in cursor.fetchall():
        print(row)

    conn.close()
  
