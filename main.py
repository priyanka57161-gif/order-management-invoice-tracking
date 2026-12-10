import sqlite3

from order_management import (
    add_order,
    view_orders,
    update_order_status
)

from invoice_management import (
    add_invoice,
    view_invoices,
    verify_invoice
)

from logistics_management import (
    add_logistics,
    view_logistics,
    update_delivery_status
)

from goods_receipt import (
    add_goods_receipt,
    view_goods_receipts
)

from reports import (
    order_report,
    invoice_report,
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

    conn.commit()
    conn.close()


def main():

    initialize_database()

    while True:

        print("\n===== ORDER MANAGEMENT SYSTEM =====")
        print("1. Add Customer Order")
        print("2. View Orders")
        print("3. Update Order Status")
        print("4. Add Invoice")
        print("5. View Invoices")
        print("6. Verify Invoice")
        print("7. Add Logistics Details")
        print("8. View Logistics")
        print("9. Update Delivery Status")
        print("10. Add Goods Receipt")
        print("11. View Goods Receipts")
        print("12. Order Report")
        print("13. Invoice Report")
        print("14. Invoice Discrepancy Report")
        print("15. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_order()
        elif choice == "2":
            view_orders()
        elif choice == "3":
            update_order_status()
        elif choice == "4":
            add_invoice()
        elif choice == "5":
            view_invoices()
        elif choice == "6":
            verify_invoice()
        elif choice == "7":
            add_logistics()
        elif choice == "8":
            view_logistics()
        elif choice == "9":
            update_delivery_status()
        elif choice == "10":
            add_goods_receipt()
        elif choice == "11":
            view_goods_receipts()
        elif choice == "12":
            order_report()
        elif choice == "13":
            invoice_report()
        elif choice == "14":
            invoice_discrepancy_report()
        elif choice == "15":
            print("Thank you for using Order Management System!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
    
