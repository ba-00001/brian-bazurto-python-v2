# Assignment 9 — Introduction to Databases and SQL

[← Course index](../README.md)

`sql_intro.py` builds a magazines/subscribers SQLite database with constraints, insert functions and three queries. `sql_intro_2.py` reads a line_items + products JOIN from `lesson.db` into pandas and writes an order summary per product.

## Submission hub — everything for this week

This README is the single link I submit for Week 9. Every deliverable is linked below, and the mindset response is at the bottom of this page.

| Deliverable | Link |
|---|---|
| **Pull request** (code + review) | [#15](https://github.com/ba-00001/brian-bazurto-python-v2/pull/15) |
| Folder on branch `assignment9` | [assignment9/](https://github.com/ba-00001/brian-bazurto-python-v2/tree/assignment9/assignment9) |
| `order_summary.csv` | [view](https://github.com/ba-00001/brian-bazurto-python-v2/blob/assignment9/assignment9/order_summary.csv) |
| `sql_intro.py` | [view](https://github.com/ba-00001/brian-bazurto-python-v2/blob/assignment9/assignment9/sql_intro.py) |
| `sql_intro_2.py` | [view](https://github.com/ba-00001/brian-bazurto-python-v2/blob/assignment9/assignment9/sql_intro_2.py) |
| Web scraping capstone — database pull request | [ctd-weather-scraping-capstone#2](https://github.com/ba-00001/ctd-weather-scraping-capstone/pull/2) |
| Web scraping capstone — repository | [ctd-weather-scraping-capstone](https://github.com/ba-00001/ctd-weather-scraping-capstone) |
| AI review (AIRHub) | Passed, no revision needed (Dec 10, 2026) |
| Mindset response | [Willingness To Experiment](#mindset-response--willingness-to-experiment) |
| Lesson page (CTD Learns) | [Week 9](https://classes.codethedream.org/course/python-100-v2/python-for-data-analysis-26.4?week=9&lesson=Intro%20to%20Databases%20and%20SQL) |

## Files

| File | What it does | Task |
|------|--------------|------|
| [`sql_intro.py`](sql_intro.py) | Creates `../db/magazines.db` with 4 tables, inserts sample rows through one function per table, prints 3 queries | 1–4 |
| [`sql_intro_2.py`](sql_intro_2.py) | JOIN from `../db/lesson.db` into a DataFrame, adds `total`, groups by `product_id`, sorts by name, writes the CSV | 5 |
| [`order_summary.csv`](order_summary.csv) | Output of `sql_intro_2.py`: 59 products with order count, total and name | 5 |

The `.db` files are not in the repo (`db/` is git-ignored except `db/.gitignore`), so they have to be created locally.

## How to run

```bash
# from the repo root: build lesson.db from the csv/ files (lesson 9)
python load_db.py

cd assignment9
python sql_intro.py      # creates/updates ../db/magazines.db
python sql_intro_2.py    # reads ../db/lesson.db, writes order_summary.csv
```

## Sample output

`python sql_intro.py`, first run:

```
Connected to ../db/magazines.db
Tables created.
Data inserted.

All subscribers:
(1, 'Maria Lopez', '120 Palm Ave, Miami, FL')
(2, 'Maria Lopez', '88 Coral Way, Miami, FL')
(3, 'James Carter', '4501 Oak St, Durham, NC')
(4, 'Ana Ruiz', '9 Bay Rd, Tampa, FL')

All magazines sorted by name:
(4, 'Esquire', 2)
(5, 'People', 3)
(3, 'Popular Mechanics', 2)
(2, 'The New Yorker', 1)
(1, 'Wired', 1)

Magazines published by Conde Nast:
(1, 'Wired', 'Conde Nast')
(2, 'The New Yorker', 'Conde Nast')

Connection closed.
```

Second run (nothing new gets inserted, the table counts stay 3 / 5 / 4 / 5):

```
Publisher Conde Nast already exists.
...
Subscriber Maria Lopez at 120 Palm Ave, Miami, FL already exists.
Subscriber Maria Lopez at 88 Coral Way, Miami, FL already exists.
...
Ana Ruiz already subscribes to The New Yorker.
Data inserted.
```

`python sql_intro_2.py`:

```
   line_item_id  quantity  product_id             product_name  price
0             1         6          45  Handcrafted Wooden Fish   8.95
1             2        20          49           Steel Sausages   5.35
...
   line_item_id  quantity  product_id             product_name  price   total
0             1         6          45  Handcrafted Wooden Fish   8.95   53.70
1             2        20          49           Steel Sausages   5.35  107.00
...
            line_item_id    total           product_name
product_id
1                     21   506.25        Fantastic Shoes
2                     28  1780.17  For repair Soft Table
3                     19   986.44               Sausages
4                     21  2058.71  Ergonomic Wooden Soap
5                     20  1767.30           Wooden Shoes
Wrote 59 products to order_summary.csv
```

First lines of `order_summary.csv`:

```
product_id,line_item_id,total,product_name
59,14,1385.8,Ball
23,12,16.56,Bike
55,19,818.12,Chair
8,12,186.88,Concrete Cheese
```

## Notes

- **Task 1** — `sqlite3.connect("../db/magazines.db")` inside `try`/`except sqlite3.Error`, closed in `finally`.
- **Task 2** — `publishers` (name UNIQUE NOT NULL), `magazines` (name UNIQUE NOT NULL, `publisher_id` NOT NULL FK to publishers, since one publisher has many magazines), `subscribers` (name and address NOT NULL, not unique), `subscriptions` (join table with FKs to subscribers and magazines, `expiration_date` TEXT NOT NULL).
- **Task 3** — `conn.execute("PRAGMA foreign_keys = 1")` right after connecting. `add_publisher`, `add_magazine`, `add_subscriber`, `add_subscription`, all with `?` parameters. Each one checks for an existing row first; `add_subscriber` checks name **and** address together, so two different Maria Lopez rows at different addresses are allowed. 3 publishers, 5 magazines, 4 subscribers, 5 subscriptions, then `conn.commit()`.
- **Task 4** — `SELECT * FROM subscribers`, `SELECT * FROM magazines ORDER BY name`, and a `JOIN` of magazines and publishers filtered to Conde Nast. Each result is printed row by row.
- **Task 5** — `pd.read_sql_query` of `line_item_id, quantity, product_id, product_name, price` with `ON line_items.product_id = products.product_id`. `df['total'] = df['quantity'] * df['price']`, then `groupby('product_id').agg({'line_item_id': 'count', 'total': 'sum', 'product_name': 'first'})`, sorted by `product_name`, written to `order_summary.csv`. I round `total` to 2 decimals before writing so the CSV doesn't have values like `3263.7000000000003`.

## Requirements checklist

- [x] Task 1 — `sql_intro.py` connects to `../db/magazines.db`, SQL inside `try`/`except`, connection closed; running it creates the file
- [x] Task 2 — `publishers`, `magazines`, `subscribers`, `subscriptions` created
- [x] Task 2 — publisher and magazine names UNIQUE + NOT NULL; FK from magazines to publishers
- [x] Task 2 — subscriber name/address NOT NULL (not unique); subscriptions has FKs to both tables and NOT NULL `expiration_date`
- [x] Task 3 — `conn.execute("PRAGMA foreign_keys = 1")` right after connect (checked: inserting a magazine with a bad `publisher_id` raises `FOREIGN KEY constraint failed`)
- [x] Task 3 — one insert function per table, `?` parameters, exceptions handled
- [x] Task 3 — subscriber dedupe checks name + address together before inserting
- [x] Task 3 — at least 3 rows per table, `conn.commit()`
- [x] Task 3 — ran it several times, no duplicate rows
- [x] Task 4 — all subscribers; magazines `ORDER BY name`; magazines for one publisher with a JOIN; all printed
- [x] Task 5 — `sql_intro_2.py` reads exactly `line_item_id, quantity, product_id, product_name, price` from the JOIN on `line_items.product_id = products.product_id`
- [x] Task 5 — first 5 rows printed, `total` column added and printed
- [x] Task 5 — `groupby('product_id')` with count / sum / first, printed
- [x] Task 5 — sorted by `product_name`, written to `assignment9/order_summary.csv`

## Mindset Response — Willingness To Experiment

> “I have not failed. I’ve just found 10,000 ways that won’t work.” — Thomas Edison

**1. Think of an example of something you have done in your life that you failed at multiple times before you succeeded. How did you keep yourself motivated to keep trying?**

Getting my Kaggle work in front of a reviewer this term. Kaggle wouldn't share publicly from my new account. I tried Colab copies and the review bot rejected them. Then I had to rebuild the notebooks so the data downloads with kagglehub, because Colab's input folder is read-only. Every try told me something new about how the pieces fit. What kept me going was writing down what failed and why, so the next try was different and not the same thing again. Compared to last class, I'm quicker now to run something small and see what breaks instead of trying to plan the perfect version first.

**2. Have you witnessed others learn from failures and then succeed? What strategies have they used?**

Yes, at the hackathons I help run and coach. The teams that do well usually aren't the ones whose first idea worked. Something breaks the night before the demo, they cut scope down to the part that works, and they explain what they'd do next. Their strategy is small steps, testing early, and asking a mentor right away instead of hiding the problem. I've also seen it in our Slack this term: people post the exact error and what they already tried, and they get unstuck faster.
