import psycopg2
from psycopg2 import pool
from src.config import POSTGRES_URL
from src.logger import logger

class DatabaseService:
    def __init__(self):
        self.connection_pool = psycopg2.pool.SimpleConnectionPool(
            1, 10, POSTGRES_URL
        )
        
    def get_connection(self):
        """Get connection from pool"""
        return self.connection_pool.getconn()
        
    def return_connection(self, conn):
        """Return connection to pool"""
        self.connection_pool.putconn(conn)
        
    def execute_query(self, query: str, params: tuple = None):
        """Execute query with connection pooling"""
        conn = self.get_connection()
        try:
            with conn.cursor() as cur:
                cur.execute(query, params)
                if cur.description:
                    columns = [desc[0] for desc in cur.description]
                    return [dict(zip(columns, row)) for row in cur.fetchall()]
                return cur.rowcount
        finally:
            self.return_connection(conn)