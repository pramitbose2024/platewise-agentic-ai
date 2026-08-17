import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent.parent / "platewise.db"


def get_connection():

    """Opens a connection to the SQLite database with row access by column name."""

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    return conn

def init_db():

    """Creates all tables if they don't already exist."""

    conn = get_connection() # creates a new connection to the SQLite database
    cursor = conn.cursor()  # creates a cursor object, which is used to execute SQL commands like CREATE TABLE, INSERT, SELECT, UPDATE, and DELETE.

    # table 1 - users
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(
        id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        address TEXT NOT NULL,
        city TEXT NOT NULL,
        created_at TEXT NOT NULL
        )
    """)

    # table 2 - user_preferences
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_preferences(
        id TEXT PRIMARY KEY,
        user_id TEXT NOT NULL,
        dietary_restrictions TEXT,
        favorite_cuisines TEXT,
        FOREIGN KEY (user_id) REFERENCES users (id)
        )
    """)

    # table 3 - orders
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders(
        id TEXT PRIMARY KEY,
        user_id TEXT NOT NULL,
        restaurant_id TEXT NOT NULL,
        restaurant_name TEXT NOT NULL,
        items TEXT NOT NULL,
        total_price REAL NOT NULL,
        amount_saved REAL NOT NULL,
        status TEXT NOT NULL,
        placed_at TEXT NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users (id)
        )
    """)

    # table 4 - order_history
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS order_history(
        id TEXT PRIMARY KEY,
        order_id TEXT NOT NULL,
        user_id TEXT NOT NULL,
        restaurant_name TEXT NOT NULL,
        total_price REAL NOT NULL,
        amount_saved REAL NOT NULL,
        placed_at TEXT NOT NULL,
        FOREIGN KEY (order_id) REFERENCES orders (id),
        FOREIGN KEY (user_id) REFERENCES users (id)
        )
    """)

    conn.commit()   # permanently saves all changes made to the database (such as inserting, updating, or deleting records)
    conn.close()    # closes the database connection


def insert_user(user_row: dict):

    """Inserts a new user row."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO users(id, name, email, address, city, created_at)
        VALUES(:id, :name, :email, :address, :city, :created_at)
    """, user_row)

    conn.commit()
    conn.close()

def get_user_by_email(email: str):

    """Returns a single user row matching the email, or None if not found."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE email = ?", (email,))

    row = cursor.fetchone()     # returns the first matching row if one exists, or 'None' if no row matches

    conn.close()

    return row

def insert_order(order_row: dict):

    """Inserts a new order row into both orders and order_history."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO orders (id, user_id, restaurant_id, restaurant_name, items, total_price, amount_saved, status, placed_at)
        VALUES (:id, :user_id, :restaurant_id, :restaurant_name, :items, :total_price, :amount_saved, :status, :placed_at)
    """, order_row)

    cursor.execute("""
        INSERT INTO order_history (id, order_id, user_id, restaurant_name, total_price, amount_saved, placed_at)
        VALUES (?, ?, ?, ?, ?, ?, ?) 
    """, (
        f"hist_{order_row['id']}",
        order_row["id"],
        order_row["user_id"],
        order_row["restaurant_name"],
        order_row["total_price"],
        order_row["amount_saved"],
        order_row["placed_at"]
    ))

    conn.commit()   # permanently saves both INSERT operations to the database
    conn.close()    # closes the database connection

def get_orders_by_user(user_id: str):

    """Returns all orders placed by a given user, most recent first."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM orders WHERE user_id = ? ORDER BY placed_at DESC", (user_id,))

    rows = cursor.fetchall()    # Returns all rows returned by the most recent SQL query and stores them in 'rows'.

    conn.close()

    return rows

def get_total_savings(user_id: str) -> float:

    """Returns the sum of amount_saved across all of a user's orders. Powers the savings dashboard."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT SUM(amount_saved) as total FROM order_history WHERE user_id = ?", (user_id,))

    row = cursor.fetchone()    # retrieves the single result row produced by the SUM() query and stores it in the 'row' variable

    conn.close()

    return row["total"] if row["total"] is not None else 0.0


def reset_db():

    """Drops all tables and recreates them empty. Useful for clean testing."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DROP TABLE IF EXISTS order_history")
    cursor.execute("DROP TABLE IF EXISTS orders")
    cursor.execute("DROP TABLE IF EXISTS users_preferences")
    cursor.execute("DROP TABLE IF EXISTS users")

    conn.commit()
    conn.close()

    init_db()