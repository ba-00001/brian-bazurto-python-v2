# Assignment 9 - magazines database
# Run this from inside the assignment9 folder so ../db/magazines.db resolves.
import sqlite3


# Task 3: one insert function per table, all parameterized


def add_publisher(cursor, name):
    try:
        cursor.execute("SELECT publisher_id FROM publishers WHERE name = ?", (name,))
        if cursor.fetchone():
            print(f"Publisher {name} already exists.")
            return
        cursor.execute("INSERT INTO publishers (name) VALUES (?)", (name,))
    except sqlite3.Error as e:
        print(f"Could not add publisher {name}: {e}")


def add_magazine(cursor, name, publisher_name):
    try:
        cursor.execute("SELECT magazine_id FROM magazines WHERE name = ?", (name,))
        if cursor.fetchone():
            print(f"Magazine {name} already exists.")
            return
        cursor.execute("SELECT publisher_id FROM publishers WHERE name = ?", (publisher_name,))
        row = cursor.fetchone()
        if row is None:
            print(f"No publisher named {publisher_name}, skipping {name}.")
            return
        cursor.execute(
            "INSERT INTO magazines (name, publisher_id) VALUES (?, ?)", (name, row[0])
        )
    except sqlite3.Error as e:
        print(f"Could not add magazine {name}: {e}")


def add_subscriber(cursor, name, address):
    # name and address aren't unique on their own, so check the pair first
    try:
        cursor.execute(
            "SELECT subscriber_id FROM subscribers WHERE name = ? AND address = ?",
            (name, address),
        )
        if cursor.fetchone():
            print(f"Subscriber {name} at {address} already exists.")
            return
        cursor.execute(
            "INSERT INTO subscribers (name, address) VALUES (?, ?)", (name, address)
        )
    except sqlite3.Error as e:
        print(f"Could not add subscriber {name}: {e}")


def add_subscription(cursor, subscriber_name, subscriber_address, magazine_name, expiration_date):
    try:
        cursor.execute(
            "SELECT subscriber_id FROM subscribers WHERE name = ? AND address = ?",
            (subscriber_name, subscriber_address),
        )
        subscriber = cursor.fetchone()
        cursor.execute("SELECT magazine_id FROM magazines WHERE name = ?", (magazine_name,))
        magazine = cursor.fetchone()
        if subscriber is None or magazine is None:
            print(f"Missing subscriber or magazine for {subscriber_name} / {magazine_name}.")
            return
        cursor.execute(
            "SELECT subscription_id FROM subscriptions WHERE subscriber_id = ? AND magazine_id = ?",
            (subscriber[0], magazine[0]),
        )
        if cursor.fetchone():
            print(f"{subscriber_name} already subscribes to {magazine_name}.")
            return
        cursor.execute(
            "INSERT INTO subscriptions (subscriber_id, magazine_id, expiration_date) VALUES (?, ?, ?)",
            (subscriber[0], magazine[0], expiration_date),
        )
    except sqlite3.Error as e:
        print(f"Could not add subscription {subscriber_name} / {magazine_name}: {e}")


conn = None
try:
    # Task 1
    conn = sqlite3.connect("../db/magazines.db")
    conn.execute("PRAGMA foreign_keys = 1")
    cursor = conn.cursor()
    print("Connected to ../db/magazines.db")

    # Task 2
    # magazines gets the FK to publishers (one publisher, many magazines).
    # subscriptions is the join table, FKs to subscribers and magazines.
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS publishers (
        publisher_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL UNIQUE
    )
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS magazines (
        magazine_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL UNIQUE,
        publisher_id INTEGER NOT NULL,
        FOREIGN KEY (publisher_id) REFERENCES publishers (publisher_id)
    )
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS subscribers (
        subscriber_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        address TEXT NOT NULL
    )
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS subscriptions (
        subscription_id INTEGER PRIMARY KEY,
        subscriber_id INTEGER NOT NULL,
        magazine_id INTEGER NOT NULL,
        expiration_date TEXT NOT NULL,
        FOREIGN KEY (subscriber_id) REFERENCES subscribers (subscriber_id),
        FOREIGN KEY (magazine_id) REFERENCES magazines (magazine_id)
    )
    """)
    print("Tables created.")

    # Task 3: populate
    add_publisher(cursor, "Conde Nast")
    add_publisher(cursor, "Hearst")
    add_publisher(cursor, "Dotdash Meredith")

    add_magazine(cursor, "Wired", "Conde Nast")
    add_magazine(cursor, "The New Yorker", "Conde Nast")
    add_magazine(cursor, "Popular Mechanics", "Hearst")
    add_magazine(cursor, "Esquire", "Hearst")
    add_magazine(cursor, "People", "Dotdash Meredith")

    add_subscriber(cursor, "Maria Lopez", "120 Palm Ave, Miami, FL")
    add_subscriber(cursor, "Maria Lopez", "88 Coral Way, Miami, FL")  # same name, different address
    add_subscriber(cursor, "James Carter", "4501 Oak St, Durham, NC")
    add_subscriber(cursor, "Ana Ruiz", "9 Bay Rd, Tampa, FL")

    add_subscription(cursor, "Maria Lopez", "120 Palm Ave, Miami, FL", "Wired", "2027-06-30")
    add_subscription(cursor, "Maria Lopez", "88 Coral Way, Miami, FL", "People", "2027-01-15")
    add_subscription(cursor, "James Carter", "4501 Oak St, Durham, NC", "Popular Mechanics", "2027-03-01")
    add_subscription(cursor, "James Carter", "4501 Oak St, Durham, NC", "Wired", "2026-12-31")
    add_subscription(cursor, "Ana Ruiz", "9 Bay Rd, Tampa, FL", "The New Yorker", "2027-09-10")

    conn.commit()
    print("Data inserted.")

    # Task 4
    print("\nAll subscribers:")
    cursor.execute("SELECT * FROM subscribers")
    for row in cursor.fetchall():
        print(row)

    print("\nAll magazines sorted by name:")
    cursor.execute("SELECT * FROM magazines ORDER BY name")
    for row in cursor.fetchall():
        print(row)

    print("\nMagazines published by Conde Nast:")
    cursor.execute("""
    SELECT magazines.magazine_id, magazines.name, publishers.name
    FROM magazines
    JOIN publishers ON magazines.publisher_id = publishers.publisher_id
    WHERE publishers.name = ?
    """, ("Conde Nast",))
    for row in cursor.fetchall():
        print(row)

except sqlite3.Error as e:
    print("Database error:", e)
finally:
    if conn:
        conn.close()
        print("\nConnection closed.")
