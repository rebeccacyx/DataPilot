import sqlite3
from contextlib import closing


def main():
    with closing(sqlite3.connect(":memory:")) as connection:
        connection.execute("""
            CREATE TABLE orders (
                product TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                unit_price_yuan INTEGER NOT NULL
            )
        """)
        connection.executemany(
            "INSERT INTO orders (product, quantity, unit_price_yuan) VALUES (?, ?, ?)",
            [
                ("苹果", 2, 5),
                ("苹果", 3, 4),
                ("香蕉", 4, 3),
            ],
        )

        (total_yuan,) = connection.execute("""
            SELECT SUM(quantity * unit_price_yuan)
            FROM orders
            WHERE product = '苹果'
        """).fetchone()

    print(f"苹果销售额：{total_yuan} 元")


if __name__ == "__main__":
    main()
