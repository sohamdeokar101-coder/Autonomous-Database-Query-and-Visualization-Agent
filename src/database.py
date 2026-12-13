import os

import duckdb
import pandas as pd

DB_PATH = "data/retail_analytics.duckdb"


def get_db_connection():
    """Returns a connection to the local DuckDB database."""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    return duckdb.connect(DB_PATH)


def init_and_seed_db():
    """Initializes DuckDB schema and populates sample transactional data."""
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS product_sales (
            order_id VARCHAR PRIMARY KEY,
            product_name VARCHAR,
            category VARCHAR,
            revenue_eur DOUBLE,
            units_sold INT,
            region VARCHAR,
            order_date DATE
        );
    """)

    # Check if data already exists
    count = conn.execute("SELECT COUNT(*) FROM product_sales;").fetchone()[0]
    if count == 0:
        sample_data = [
            (
                "ORD_101",
                "Bosch Series 6 Espresso Machine",
                "Appliances",
                899.00,
                12,
                "Bavaria",
                "2026-08-01",
            ),
            (
                "ORD_102",
                "Siemens iQ500 Washing Machine",
                "Appliances",
                1250.50,
                8,
                "Berlin",
                "2026-08-02",
            ),
            (
                "ORD_103",
                "Adidas Ultraboost 5 Sneakers",
                "Apparel",
                180.00,
                45,
                "Bavaria",
                "2026-08-03",
            ),
            (
                "ORD_104",
                "Puma German Football Jersey",
                "Apparel",
                90.00,
                60,
                "Hamburg",
                "2026-08-04",
            ),
            (
                "ORD_105",
                "Bosch Series 6 Espresso Machine",
                "Appliances",
                899.00,
                15,
                "Berlin",
                "2026-08-05",
            ),
            (
                "ORD_106",
                "SAP Enterprise Software License",
                "Software",
                4500.00,
                3,
                "Bavaria",
                "2026-08-06",
            ),
            ("ORD_107", "Adidas Ultraboost 5 Sneakers", "Apparel", 180.00, 30, "NRW", "2026-08-07"),
            (
                "ORD_108",
                "Siemens iQ500 Washing Machine",
                "Appliances",
                1250.50,
                10,
                "Bavaria",
                "2026-08-08",
            ),
        ]

        df = pd.DataFrame(
            sample_data,
            columns=[
                "order_id",
                "product_name",
                "category",
                "revenue_eur",
                "units_sold",
                "region",
                "order_date",
            ],
        )

        conn.register("df_sample", df)
        conn.execute("INSERT INTO product_sales SELECT * FROM df_sample;")

    conn.close()


def get_database_schema() -> str:
    """Returns the DuckDB DDL schema for prompt context."""
    return """
    Table: product_sales
    Columns:
      - order_id (VARCHAR)
      - product_name (VARCHAR)
      - category (VARCHAR)
      - revenue_eur (DOUBLE)
      - units_sold (INT)
      - region (VARCHAR)
      - order_date (DATE)
    """


if __name__ == "__main__":
    init_and_seed_db()
    print("✅ DuckDB Database initialized and seeded with sample data.")
