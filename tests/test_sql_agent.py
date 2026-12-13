from src.database import init_and_seed_db
from src.tools import execute_sql_query


def test_database_query():
    init_and_seed_db()
    success, df = execute_sql_query("SELECT COUNT(*) AS cnt FROM product_sales;")
    assert success is True
    assert df.iloc[0]["cnt"] > 0


def test_clean_sql_text_keeps_query_intact():
    from src.tools import clean_sql_text

    assert clean_sql_text("```sql\nselect * from sales\n```") == "select * from sales"
    assert clean_sql_text("select * from sales") == "select * from sales"
    assert clean_sql_text("```\nSELECT 1;\n```") == "SELECT 1;"
