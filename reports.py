import sqlite3

def connect_db():
    return sqlite3.connect("order_management.db")


def order_report():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT order_id, customer_id, order_status, total_amount
    FROM orders
    """)

    print("\n--- ORDER REPORT ---")

    for row in cursor.fetchall():
        print(row)

    conn.close()


def invoice_report():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT invoice_id, order_id, invoice_amount, payment_status
    FROM invoices
    """)

    print("\n--- INVOICE REPORT ---")

    for row in cursor.fetchall():
        print(row)

    conn.close()


def invoice_discrepancy_report():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT orders.order_id,
           orders.total_amount,
           invoices.invoice_amount
    FROM orders
    JOIN invoices
    ON orders.order_id = invoices.order_id
    WHERE orders.total_amount != invoices.invoice_amount
    """)

    print("\n--- INVOICE DISCREPANCIES ---")

    discrepancies = cursor.fetchall()

    if discrepancies:
        for row in discrepancies:
            print(row)
    else:
        print("No invoice discrepancies found.")

    conn.close()
  
