# Assignment 10 — Advanced SQL and Database Integration

[← Course index](../README.md)

`advanced_sql.py` runs four queries against `lesson.db`: order totals with JOINs, average order price per customer with a subquery, a new order inserted in one transaction, and employees with more than 5 orders using HAVING.

## Submission hub — everything for this week

This README is the single link I submit for Week 10. Every deliverable is linked below, and the mindset response is at the bottom of this page.

| Deliverable | Link |
|---|---|
| **Pull request** (code + review) | [#16](https://github.com/ba-00001/brian-bazurto-python-v2/pull/16) |
| Folder on branch `assignment10` | [assignment10/](https://github.com/ba-00001/brian-bazurto-python-v2/tree/assignment10/assignment10) |
| `advanced_sql.py` | [view](https://github.com/ba-00001/brian-bazurto-python-v2/blob/assignment10/assignment10/advanced_sql.py) |
| Web scraping capstone — database pull request | [ctd-weather-scraping-capstone#2](https://github.com/ba-00001/ctd-weather-scraping-capstone/pull/2) |
| Web scraping capstone — repository | [ctd-weather-scraping-capstone](https://github.com/ba-00001/ctd-weather-scraping-capstone) |
| AI review (AIRHub) | Passed, no revision needed (Dec 10, 2026) |
| Mindset response | [Peer Collaboration](#mindset-response--peer-collaboration) |
| Lesson page (CTD Learns) | [Week 10](https://classes.codethedream.org/course/python-100-v2/python-for-data-analysis-26.4?week=10&lesson=Advanced%20SQL%20and%20Database%20Integration) |

## Files

| File | What it does | Task |
|------|--------------|------|
| [`advanced_sql.py`](advanced_sql.py) | Opens `../db/lesson.db`, runs Tasks 1–4, prints each result, closes the connection | 1–4 |

## How to run

```bash
# from the repo root, build (or reset) lesson.db
python load_db.py

cd assignment10
python advanced_sql.py
```

**Each run adds one new order** for Perez and Sons (with 5 line items). Running it again doesn't break anything, it just creates another order with the next `order_id`. That also changes Perez and Sons' average in Task 2 and Miranda Harris' count in Task 4 on later runs. Run `load_db.py` again (answer `y`) to reset the database.

## Sample output

First run on a fresh `lesson.db` (Task 2 trimmed, it prints all 100 customers):

```
Task 1: total price of the first 5 orders
order 1: 513.50
order 2: 38.24
order 3: 242.85
order 4: 793.33
order 5: 271.84

Task 2: average order price per customer
Short, Taylor and Brown 430.1466666666667
Glover-Hernandez 493.46000000000004
Conrad-Harris 168.13
Patterson-Smith None
...
Perez and Sons 248.1275
...
(100 customers)

Task 3: new order for Perez and Sons
customer_id=16, employee_id=7, product_ids=[23, 18, 43, 9, 44]
Created order 250
(1110, 10, 'Bike')
(1111, 10, 'Shirt')
(1112, 10, 'Salad')
(1113, 10, 'Unbranded Wooden Keyboard')
(1114, 10, 'Practical Tuna')

Task 4: employees with more than 5 orders
(1, 'Cindy', 'Wade', 12)
(2, 'David', 'Thornton', 13)
(3, 'Lauren', 'Martinez', 14)
(4, 'Kenneth', 'White', 8)
...
(7, 'Miranda', 'Harris', 13)
...
(19, 'Matthew', 'Meyers', 18)
(20, 'Thomas', 'Calderon', 11)
(20 employees)
```

Second run: Task 3 creates order 251 with line items 1115–1119, Miranda Harris goes to 14 orders, still 20 employees, no errors.

## Notes

- **Task 1** — `orders` JOIN `line_items` JOIN `products`, `SUM(p.price * li.quantity)`, `GROUP BY order_id`, `ORDER BY order_id`, `LIMIT 5`. No subquery.
- **Task 2** — Subquery returns one row per order with `customer_id AS customer_id_b` and `SUM(...) AS total_price`. The outer query LEFT JOINs `customers` to it on `customer_id = customer_id_b`, groups by customer and returns `customer_name` and `AVG(total_price)`. Customers with no orders show `None`.
- **Task 3** — `PRAGMA foreign_keys = 1` right after connecting. Three SELECTs get the customer_id (Perez and Sons), employee_id (Miranda Harris) and the 5 cheapest product_ids from the data. The order INSERT uses `RETURNING order_id`, then 5 line_items INSERTs with quantity 10. All of it is one transaction: `commit()` at the end, `rollback()` if anything fails. Then a SELECT with a JOIN prints line_item_id, quantity and product name for the new order.
- **Task 4** — `employees` JOIN `orders`, `GROUP BY employee_id`, `COUNT(order_id)`, `HAVING COUNT(order_id) > 5`. Prints employee_id, first_name, last_name, count.

## Requirements checklist

- [x] `advanced_sql.py` in `assignment10/`, connects to `../db/lesson.db`, closes the connection, each task marked with a comment
- [x] Task 1 — JOIN of orders, line_items, products with `GROUP BY` / `SUM` / `ORDER BY` / `LIMIT 5`; totals 513.5, 38.24, 242.85, 793.33, 271.84
- [x] Task 2 — subquery with `AS total_price` and `AS customer_id_b`, LEFT JOIN from customers, `GROUP BY` after the subquery, `AVG`; 100 rows
- [x] Task 3 — `conn.execute("PRAGMA foreign_keys = 1")` right after connecting
- [x] Task 3 — customer_id (16), employee_id (7) and the 5 cheapest product_ids come from SELECTs, not hard-coded
- [x] Task 3 — order INSERT uses `RETURNING order_id`; no primary keys given in the INSERTs
- [x] Task 3 — order + 5 line_items in one transaction (checked on a copy of the db that a failed line_item insert rolls back the order too)
- [x] Task 3 — SELECT with JOIN prints 5 rows: Bike, Shirt, Salad, Unbranded Wooden Keyboard, Practical Tuna, quantity 10 each
- [x] Task 4 — JOIN employees + orders, `GROUP BY`, `COUNT`, filtered with `HAVING`; 20 rows (counts 8–18)
- [x] Running the script twice works (adds a second order, no errors)

## Mindset Response — Peer Collaboration

> “Talk is cheap. Show me the code.” — Linus Torvalds

**1. How is collaboration used in your own family/culture/current workplace/etc.?**

Last class I wrote that in my family collaboration is verbal and you know what's going on because you were in the room. What changed is that most of my collaboration now is written. As an RA, and running the 305 hackathon series with partner clubs (GDG, ColorStack, CAHSI and others), it all happens in shared docs, group chats and checklists, because people are never in the same room at the same time. The README and PR habits from this course carry straight over: if it isn't written down, the next person can't pick it up.

**2. What’s one challenge you personally encounter while collaborating with others and what can you do to overcome the challenge?**

Same one as last class, and I didn't fix it: I go quiet when I'm behind. I'm behind again this term on weeks 7 to 10, and I didn't tell anyone early. Zoe's announcement about not falling more than two assignments behind made that clear. My plan is the 30-minute rule I wrote last time, plus one more: if I'm going to miss a due date, I message the cohort leader before the date, not after.

**3. What’s one topic you want to start collaborating with classmates on this week?**

SQL subqueries and JOINs for the capstone database. There are several ways to write the Task 2 subquery (average order total per customer), and I'd like to compare approaches with someone on a screen share. I'd also like a second pair of eyes on how I'm splitting my scraped weather data into tables before I build the dashboard on top of it.
