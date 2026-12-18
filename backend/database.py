import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "database.db"


def get_connection():

    connection = sqlite3.connect(DB_PATH)

    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def create_tables():

    connection = get_connection()
    cursor = connection.cursor()

    # Create shopping trips table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS shopping_trips (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            store TEXT NOT NULL,
            purchase_date TEXT NOT NULL
        )
    """)

    # Create purchase items table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS purchase_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            trip_id INTEGER NOT NULL,
            item_name TEXT NOT NULL,
            amount REAL NOT NULL CHECK(amount >= 0),
            category TEXT NOT NULL,

            FOREIGN KEY (trip_id)
                REFERENCES shopping_trips(id)
                ON DELETE CASCADE
        )
    """)

    connection.commit()
    connection.close()


def add_shopping_trip(store, purchase_date, items):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        # Insert shopping trip
        cursor.execute("""
            INSERT INTO shopping_trips (store, purchase_date)
            VALUES (?, ?)
        """, (store, purchase_date))

        # Get the ID of the newly created trip
        trip_id = cursor.lastrowid

        # Insert each purchased item
        for item in items:
            cursor.execute("""
                INSERT INTO purchase_items
                (trip_id, item_name, amount, category)
                VALUES (?, ?, ?, ?)
            """, (
                trip_id,
                item["item_name"],
                item["amount"],
                item["category"]
            ))

        connection.commit()

        print(f"Shopping trip saved successfully! Trip ID: {trip_id}")

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_shopping_trips(start_date=None, end_date=None):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
        SELECT id, store, purchase_date
        FROM shopping_trips
        WHERE 1=1
    """

    parameters = []

    if start_date:
        query += " AND purchase_date >= ?"
        parameters.append(start_date)

    if end_date:
        query += " AND purchase_date <= ?"
        parameters.append(end_date)

    query += " ORDER BY purchase_date DESC"

    cursor.execute(query, parameters)

    trips = cursor.fetchall()
    connection.close()

    return trips


def get_trip_total(trip_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT SUM(amount)
        FROM purchase_items
        WHERE trip_id = ?
    """, (trip_id,))

    total = cursor.fetchone()[0]
    connection.close()

    return total if total is not None else 0


def get_trip_items(trip_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT item_name, amount, category
        FROM purchase_items
        WHERE trip_id = ?
    """, (trip_id,))

    items = cursor.fetchall()
    connection.close()

    return items


def get_spending_by_category(start_date=None, end_date=None):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
        SELECT purchase_items.category, SUM(purchase_items.amount)
        FROM purchase_items
        JOIN shopping_trips
            ON purchase_items.trip_id = shopping_trips.id
        WHERE 1=1
    """

    parameters = []

    if start_date:
        query += " AND shopping_trips.purchase_date >= ?"
        parameters.append(start_date)

    if end_date:
        query += " AND shopping_trips.purchase_date <= ?"
        parameters.append(end_date)

    query += """
        GROUP BY purchase_items.category
        ORDER BY SUM(purchase_items.amount) DESC
    """

    cursor.execute(query, parameters)

    results = cursor.fetchall()
    connection.close()

    return results


def get_spending_by_store(start_date=None, end_date=None):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
        SELECT shopping_trips.store, SUM(purchase_items.amount)
        FROM shopping_trips
        JOIN purchase_items
            ON shopping_trips.id = purchase_items.trip_id
        WHERE 1=1
    """

    parameters = []

    if start_date:
        query += " AND shopping_trips.purchase_date >= ?"
        parameters.append(start_date)

    if end_date:
        query += " AND shopping_trips.purchase_date <= ?"
        parameters.append(end_date)

    query += """
        GROUP BY shopping_trips.store
        ORDER BY SUM(purchase_items.amount) DESC
    """

    cursor.execute(query, parameters)

    results = cursor.fetchall()
    connection.close()

    return results


def get_monthly_spending(start_date=None, end_date=None):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
        SELECT
            strftime('%Y-%m', shopping_trips.purchase_date) AS month,
            SUM(purchase_items.amount)
        FROM shopping_trips
        JOIN purchase_items
            ON shopping_trips.id = purchase_items.trip_id
        WHERE 1=1
    """

    parameters = []

    if start_date:
        query += " AND shopping_trips.purchase_date >= ?"
        parameters.append(start_date)

    if end_date:
        query += " AND shopping_trips.purchase_date <= ?"
        parameters.append(end_date)

    query += """
        GROUP BY month
        ORDER BY month ASC
    """

    cursor.execute(query, parameters)

    results = cursor.fetchall()
    connection.close()

    return results


if __name__ == "__main__":
    create_tables()

    results = get_monthly_spending()

    print("\nMonthly Spending")
    print("----------------")

    for month, total in results:
        print(f"{month}: ${total:.2f}")
