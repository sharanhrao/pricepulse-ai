import sqlite3
from datetime import datetime
import os

DB_PATH = "data/pricepulse.db"


def connect():
    os.makedirs("data", exist_ok=True)
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        slug TEXT UNIQUE,
        name TEXT,
        url TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS prices (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_slug TEXT,
        price REAL,
        timestamp TEXT
    )
    """)

    conn.commit()
    conn.close()


def add_product(slug, name, url):
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "INSERT OR IGNORE INTO products (slug, name, url) VALUES (?, ?, ?)",
        (slug, name, url)
    )

    conn.commit()
    conn.close()


def get_product(slug):
    conn = connect()
    cur = conn.cursor()

    cur.execute("SELECT name, url FROM products WHERE slug = ?", (slug,))
    result = cur.fetchone()

    conn.close()
    return result


def insert_price(slug, price):
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO prices (product_slug, price, timestamp) VALUES (?, ?, ?)",
        (slug, price, datetime.now().isoformat())
    )

    conn.commit()
    conn.close()


def get_prices_for_product(slug):
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "SELECT price, timestamp FROM prices WHERE product_slug = ? ORDER BY timestamp",
        (slug,)
    )

    rows = cur.fetchall()
    conn.close()

    return rows