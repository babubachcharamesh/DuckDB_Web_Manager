import duckdb
import os

# List of database names to create
databases = ['sales_db.duckdb', 'inventory_db.duckdb', 'analytics_db.duckdb']

# Sample data for each table
customers_data = [
    (1, 'Alice Johnson', 'alice@example.com'),
    (2, 'Bob Smith', 'bob@example.com'),
    (3, 'Charlie Brown', 'charlie@example.com')
]

orders_data = [
    (101, 1, '2025-11-01', 299.99),
    (102, 2, '2025-11-15', 149.50),
    (103, 1, '2025-11-20', 89.99)
]

products_data = [
    ('P001', 'Laptop', 999.99),
    ('P002', 'Mouse', 25.50),
    ('P003', 'Keyboard', 79.99)
]

for db_name in databases:
    print(f"\nCreating database: {db_name}")
    
    # Connect to a new (or existing) database file
    con = duckdb.connect(database=db_name, read_only=False)
    
    # Create tables and insert sample data
    con.execute("CREATE TABLE IF NOT EXISTS customers (id INTEGER, name VARCHAR, email VARCHAR)")
    con.execute("CREATE TABLE IF NOT EXISTS orders (order_id INTEGER, customer_id INTEGER, order_date DATE, amount DECIMAL(10,2))")
    con.execute("CREATE TABLE IF NOT EXISTS products (product_code VARCHAR, name VARCHAR, price DECIMAL(10,2))")
    
    # Insert sample data (clear existing if any)
    con.execute("DELETE FROM customers")
    con.execute("DELETE FROM orders")
    con.execute("DELETE FROM products")
    
    # Insert customers
    con.executemany("INSERT INTO customers VALUES (?, ?, ?)", customers_data)
    
    # Insert orders
    con.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", orders_data)
    
    # Insert products
    con.executemany("INSERT INTO products VALUES (?, ?, ?)", products_data)
    
    # Verify the data
    print("   Table: customers")
    print(con.execute("SELECT * FROM customers").fetchdf())
    
    print("   Table: orders")
    print(con.execute("SELECT * FROM orders").fetchdf())
    
    print("   Table: products")
    print(con.execute("SELECT * FROM products").fetchdf())
    
    # Close connection
    con.close()
    
    print(f"Database '{db_name}' created successfully with 3 tables and sample data!")

print("\nAll three databases have been created:")
for db in databases:
    print(f" - {os.path.abspath(db)}")