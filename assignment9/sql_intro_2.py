# Assignment 9 - Task 5: order summary from lesson.db with pandas
# Run from inside assignment9. lesson.db is made by running load_db.py from the repo root.
import sqlite3

import pandas as pd

conn = None
try:
    conn = sqlite3.connect("../db/lesson.db")

    sql = """
    SELECT line_items.line_item_id, line_items.quantity, line_items.product_id,
           products.product_name, products.price
    FROM line_items
    JOIN products ON line_items.product_id = products.product_id
    """
    df = pd.read_sql_query(sql, conn)
    print(df.head())

    df["total"] = df["quantity"] * df["price"]
    print(df.head())

    summary = df.groupby("product_id").agg(
        {"line_item_id": "count", "total": "sum", "product_name": "first"}
    )
    print(summary.head())

    summary = summary.sort_values("product_name")
    summary["total"] = summary["total"].round(2)  # drop float tails like 3263.7000000000003

    summary.to_csv("order_summary.csv")
    print(f"Wrote {len(summary)} products to order_summary.csv")
except (sqlite3.Error, pd.errors.DatabaseError) as e:
    print("Database error:", e)
finally:
    if conn:
        conn.close()
