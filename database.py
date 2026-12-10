
import sqlite3
import os

DATABASE_NAME = os.getenv("DATABASE_NAME", "wiremit.db")


# Connect to the database
def get_connection():
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


# Create all required database tables
def create_tables():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS recipients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            account_number TEXT NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES customers(id),
            UNIQUE (id, customer_id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transfers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL,
            recipient_id INTEGER NOT NULL,
            amount_cents INTEGER NOT NULL,
            fee_cents INTEGER NOT NULL,
            total_cents INTEGER NOT NULL,
            status TEXT NOT NULL DEFAULT 'PENDING',
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (customer_id)
                REFERENCES customers(id),

            FOREIGN KEY (recipient_id, customer_id)
                REFERENCES recipients(id, customer_id),

            CHECK (amount_cents BETWEEN 1000 AND 100000),
            CHECK (fee_cents >= 0),
            CHECK (total_cents = amount_cents + fee_cents),
            CHECK (status IN ('PENDING', 'PAID', 'FAILED', 'CANCELLED'))
        )
    """)

    connection.commit()
    connection.close()


# Insert sample customers and recipients
def insert_sample_data():
    connection = get_connection()
    cursor = connection.cursor()

    # Sample customers
    customers = [
        ("Tendai Moyo", "tendai@example.com"),
        ("Rudo Ncube", "rudo@example.com"),
        ("Brian Dube", "brian@example.com")
    ]

    for name, email in customers:
        cursor.execute(
            "INSERT OR IGNORE INTO customers (name, email) VALUES (?, ?)",
            (name, email)
        )

    # Sample recipients
    recipients = [
        ("tendai@example.com", "Sarah Moyo", "ACC10001"),
        ("tendai@example.com", "John Moyo", "ACC10002"),
        ("rudo@example.com", "Mary Ncube", "ACC20001"),
        ("brian@example.com", "Peter Dube", "ACC30001")
    ]

    for customer_email, recipient_name, account_number in recipients:
        customer = cursor.execute(
            "SELECT id FROM customers WHERE email = ?",
            (customer_email,)
        ).fetchone()

        if customer:
            existing = cursor.execute(
                """SELECT id FROM recipients
                   WHERE customer_id = ? AND account_number = ?""",
                (customer["id"], account_number)
            ).fetchone()

            if not existing:
                cursor.execute(
                    """INSERT INTO recipients
                       (customer_id, name, account_number)
                       VALUES (?, ?, ?)""",
                    (customer["id"], recipient_name, account_number)
                )

    connection.commit()
    connection.close()


# Initialise the database and load sample records
def initialize_database():
    create_tables()
    insert_sample_data()

    connection = get_connection()

    transfer_count = connection.execute(
        "SELECT COUNT(*) FROM transfers"
    ).fetchone()[0]

    connection.close()

    # Load sample transfers only when the database is empty
    if transfer_count == 0:
        sample_file = os.path.join(
            os.path.dirname(__file__),
            "sample_data.sql"
        )

        connection = get_connection()

        with open(sample_file, "r", encoding="utf-8") as file:
            connection.executescript(file.read())

        connection.close()

# Display database table structures and sample record counts
def show_database_information():
    connection = get_connection()

    print("\nDATABASE TABLE STRUCTURES\n")

    tables = ["customers", "recipients", "transfers"]

    for table in tables:
        columns = connection.execute(
            f"PRAGMA table_info({table})"
        ).fetchall()

        print(f"{table.upper()}: {[column['name'] for column in columns]}")

        count = connection.execute(
            f"SELECT COUNT(*) FROM {table}"
        ).fetchone()[0]

        print(f"Number of {table}: {count}\n")

    connection.close()


# Run database setup and insert sample data
if __name__ == "__main__":
    create_tables()
    insert_sample_data()
    show_database_information()

    print("Wiremit database setup completed successfully!")
