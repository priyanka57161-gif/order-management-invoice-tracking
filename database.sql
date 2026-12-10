CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    customer_name TEXT,
    email TEXT,
    city TEXT
);

CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date TEXT,
    order_status TEXT,
    total_amount REAL
);

CREATE TABLE IF NOT EXISTS purchase_orders (
    po_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    po_date TEXT,
    po_status TEXT
);

CREATE TABLE IF NOT EXISTS invoices (
    invoice_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    invoice_amount REAL,
    payment_status TEXT
);

CREATE TABLE IF NOT EXISTS goods_receipts (
    receipt_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    received_date TEXT,
    received_quantity INTEGER
);

CREATE TABLE IF NOT EXISTS logistics (
    logistics_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    transport_mode TEXT,
    freight_cost REAL,
    delivery_status TEXT
);
