import sqlite3

from order_management import (
    add_order, view_orders, update_order_status
)

from invoice_management import (
    add_invoice, view_invoices, verify_invoice
)

from logistics_management import (
    add_logistics, view_logistics, update_delivery_status
)

from goods_receipt import (
    add_goods_receipt, view_goods_receipts
)

from purchase_order_management import (
    add_purchase_order,
    view_purchase_orders,
    update_purchase_order
)

from reports import (
    order_report, invoice_report,
    invoice_discrepancy_report
)


def initialize_database():
    conn = sqlite3.connect("order_management.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        customer_id INTEGER PRIMARY KEY,
        customer_name TEXT,
        email TEXT,
        city TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        order_id INTEGER PRIMARY KEY,
        customer_id INTEGER,
        order_date TEXT,
        order_status TEXT,
        total_amount REAL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS invoices (
        invoice_id INTEGER PRIMARY KEY,
        order_id INTEGER,
        invoice_amount REAL,
        payment_status TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS purchase_orders (
        po_id INTEGER PRIMARY KEY,
        order_id INTEGER,
        po_date TEXT,
        po_status TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS logistics (
        logistics_id INTEGER PRIMARY KEY,
        order_id INTEGER,
        transport_mode TEXT,
        freight_cost REAL,
        delivery_status TEXT
    )
    """)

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


def main():

    initialize_database()

    while True:

        print("\n===== ORDER MANAGEMENT SYSTEM =====")
        print("1. Add Customer Order")
        print("2. View Orders")
        print("3. Update Order Status")
        print("4. Add Purchase Order")
        print("5. View Purchase Orders")
        print("6. Update Purchase Order")
        print("7. Add Invoice")
        print("8. View Invoices")
        print("9. Verify Invoice")
        print("10. Add Logistics Details")
        print("11. View Logistics")
        print("12. Update Delivery Status")
        print("13. Add Goods Receipt")
        print("14. View Goods Receipts")
        print("15. Order Report")
        print("16. Invoice Report")
        print("17. Invoice Discrepancy Report")
        print("18. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_order()
        elif choice == "2":
            view_orders()
        elif choice == "3":
            update_order_status()
        elif choice == "4":
            add_purchase_order()
        elif choice == "5":
            view_purchase_orders()
        elif choice == "6":
            update_purchase_order()
        elif choice == "7":
            add_invoice()
        elif choice == "8":
            view_invoices()
        elif choice == "9":
            verify_invoice()
        elif choice == "10":
            add_logistics()
        elif choice == "11":
            view_logistics()
        elif choice == "12":
            update_delivery_status()
        elif choice == "13":
            add_goods_receipt()
        elif choice == "14":
            view_goods_receipts()
        elif choice == "15":
            order_report()
        elif choice == "16":
            invoice_report()
        elif choice == "17":
            invoice_discrepancy_report()
        elif choice == "18":
            print("Thank you for using Order Management System!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
    
