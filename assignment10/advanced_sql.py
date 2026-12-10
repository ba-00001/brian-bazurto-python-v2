# Assignment 10 - advanced SQL against lesson.db
# Run from inside assignment10 so ../db/lesson.db resolves.
import sqlite3
from datetime import date

conn = None
try:
    conn = sqlite3.connect("../db/lesson.db")
    conn.execute("PRAGMA foreign_keys = 1")
    cursor = conn.cursor()

    # Task 1: total price of the first 5 orders
    print("Task 1: total price of the first 5 orders")
    cursor.execute("""
    SELECT o.order_id, SUM(p.price * li.quantity) AS total_price
    FROM orders o
    JOIN line_items li ON o.order_id = li.order_id
    JOIN products p ON li.product_id = p.product_id
    GROUP BY o.order_id
    ORDER BY o.order_id
    LIMIT 5
    """)
    for order_id, total_price in cursor.fetchall():
        print(f"order {order_id}: {total_price:.2f}")

    # Task 2: average order price per customer (subquery)
    print("\nTask 2: average order price per customer")
    cursor.execute("""
    SELECT c.customer_name, AVG(t.total_price) AS average_total_price
    FROM customers c
    LEFT JOIN (
        SELECT o.customer_id AS customer_id_b, SUM(p.price * li.quantity) AS total_price
        FROM orders o
        JOIN line_items li ON o.order_id = li.order_id
        JOIN products p ON li.product_id = p.product_id
        GROUP BY o.order_id
    ) t ON c.customer_id = t.customer_id_b
    GROUP BY c.customer_id
    """)
    rows = cursor.fetchall()
    for name, avg_price in rows:
        print(name, avg_price)
    print(f"({len(rows)} customers)")

    # Task 3: new order for Perez and Sons, entered by Miranda Harris,
    # 10 of each of the 5 cheapest products. All inserts in one transaction.
    print("\nTask 3: new order for Perez and Sons")
    cursor.execute("SELECT customer_id FROM customers WHERE customer_name = ?", ("Perez and Sons",))
    customer_id = cursor.fetchone()[0]

    cursor.execute(
        "SELECT employee_id FROM employees WHERE first_name = ? AND last_name = ?",
        ("Miranda", "Harris"),
    )
    employee_id = cursor.fetchone()[0]

    cursor.execute("SELECT product_id FROM products ORDER BY price LIMIT 5")
    product_ids = [row[0] for row in cursor.fetchall()]
    print(f"customer_id={customer_id}, employee_id={employee_id}, product_ids={product_ids}")

    try:
        cursor.execute(
            "INSERT INTO orders (customer_id, employee_id, date) VALUES (?, ?, ?) RETURNING order_id",
            (customer_id, employee_id, date.today().isoformat()),
        )
        order_id = cursor.fetchone()[0]
        for product_id in product_ids:
            cursor.execute(
                "INSERT INTO line_items (order_id, product_id, quantity) VALUES (?, ?, ?)",
                (order_id, product_id, 10),
            )
        conn.commit()
        print(f"Created order {order_id}")
    except sqlite3.Error as e:
        conn.rollback()
        print("Order rolled back:", e)
        raise

    cursor.execute("""
    SELECT li.line_item_id, li.quantity, p.product_name
    FROM line_items li
    JOIN products p ON li.product_id = p.product_id
    WHERE li.order_id = ?
    """, (order_id,))
    for row in cursor.fetchall():
        print(row)

    # Task 4: employees with more than 5 orders
    print("\nTask 4: employees with more than 5 orders")
    cursor.execute("""
    SELECT e.employee_id, e.first_name, e.last_name, COUNT(o.order_id) AS order_count
    FROM employees e
    JOIN orders o ON e.employee_id = o.employee_id
    GROUP BY e.employee_id
    HAVING COUNT(o.order_id) > 5
    """)
    rows = cursor.fetchall()
    for row in rows:
        print(row)
    print(f"({len(rows)} employees)")

except sqlite3.Error as e:
    print("Database error:", e)
finally:
    if conn:
        conn.close()
