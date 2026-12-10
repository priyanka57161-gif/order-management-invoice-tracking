import sqlite3

from customer_management import add_customer, view_customers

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
    add_purchase_order, view_purchase_orders,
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

    conn.commit()
    conn.close()


def main():
    initialize_database()

    while True:
        print("\n===== ORDER MANAGEMENT SYSTEM =====")
        print("1. Add Customer")
        print("2. View Customers")
        print("3. Add Customer Order")
        print("4. View Orders")
        print("5. Update Order Status")
        print("6. Add Purchase Order")
        print("7. View Purchase Orders")
        print("8. Update Purchase Order")
        print("9. Add Invoice")
        print("10. View Invoices")
        print("11. Verify Invoice")
        print("12. Add Logistics Details")
        print("13. View Logistics")
        print("14. Update Delivery Status")
        print("15. Add Goods Receipt")
        print("16. View Goods Receipts")
        print("17. Order Report")
        print("18. Invoice Report")
        print("19. Invoice Discrepancy Report")
        print("20. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_customer()
        elif choice == "2":
            view_customers()
        elif choice == "3":
            add_order()
        elif choice == "4":
            view_orders()
        elif choice == "5":
            update_order_status()
        elif choice == "6":
            add_purchase_order()
        elif choice == "7":
            view_purchase_orders()
        elif choice == "8":
            update_purchase_order()
        elif choice == "9":
            add_invoice()
        elif choice == "10":
            view_invoices()
        elif choice == "11":
            verify_invoice()
        elif choice == "12":
            add_logistics()
        elif choice == "13":
            view_logistics()
        elif choice == "14":
            update_delivery_status()
        elif choice == "15":
            add_goods_receipt()
        elif choice == "16":
            view_goods_receipts()
        elif choice == "17":
            order_report()
        elif choice == "18":
            invoice_report()
        elif choice == "19":
            invoice_discrepancy_report()
        elif choice == "20":
            print("Thank you for using Order Management System!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
    
