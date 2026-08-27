from src.database import init_and_seed_db
from src.tools import execute_sql_query

def test_database_query():
    init_and_seed_db()
    success, df = execute_sql_query("SELECT COUNT(*) AS cnt FROM product_sales;")
    assert success is True
    assert df.iloc[0]["cnt"] > 0