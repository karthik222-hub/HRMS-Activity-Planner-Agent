#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import psycopg2
from src.config import POSTGRES_URL

def create_tables():
    """Create missing tables"""
    
    try:
        conn = psycopg2.connect(POSTGRES_URL)
        conn.autocommit = True
        
        with open('infra/db/schemas.sql', 'r') as f:
            schema_sql = f.read()
        
        with conn.cursor() as cur:
            cur.execute(schema_sql)
            print("Tables created successfully!")
            
            # Check what tables exist now
            cur.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public'")
            tables = [row[0] for row in cur.fetchall()]
            print(f"Available tables: {tables}")
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    create_tables()