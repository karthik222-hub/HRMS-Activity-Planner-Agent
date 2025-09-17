import psycopg2
from src.config import POSTGRES_URL

def run_migrations():
    """Run database schema migrations"""
    conn = psycopg2.connect(POSTGRES_URL)
    conn.autocommit = True
    
    with open('infra/db/schemas.sql', 'r') as f:
        schema_sql = f.read()
    
    with conn.cursor() as cur:
        cur.execute(schema_sql)
    
    conn.close()

if __name__ == "__main__":
    run_migrations()