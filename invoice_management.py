
import sqlite3

def connect_db():
    return sqlite3.connect("order_management.db")


def create_invoice_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS invoices (
        invoice_id INTEGER PRIMARY KEY,
        order_id INTEGER,
        invoice_amount REAL,
        payment_status TEXT
    )
    """)

    conn.commit()
    conn.close()


def add_invoice():
    create_invoice_table()

    conn = connect_db()
    cursor = conn.cursor()

    invoice_id = int(input("Enter Invoice ID: "))
    order_id = int(input("Enter Order ID: "))
    amount = float(input("Enter Invoice Amount: "))

    cursor.execute("""
    INSERT INTO invoices
    VALUES (?, ?, ?, ?)
    """, (invoice_id, order_id, amount, "Pending"))

    conn.commit()
    conn.close()

    print("Invoice added successfully!")


def view_invoices():
    create_invoice_table()

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM invoices")

    for invoice in cursor.fetchall():
        print(invoice)

    conn.close()


def verify_invoice():
    create_invoice_table()

    conn = connect_db()
    cursor = conn.cursor()

    invoice_id = int(input("Enter Invoice ID: "))

    cursor.execute("""
    SELECT invoice_amount
    FROM invoices
    WHERE invoice_id = ?
    """, (invoice_id,))

    invoice = cursor.fetchone()

    if invoice:
        print("Invoice Amount:", invoice[0])
        print("Invoice record found.")
    else:
        print("Invoice not found.")

    conn.close()
  
