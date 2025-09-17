import os
from dotenv import load_dotenv

load_dotenv()

POSTGRES_URL = os.getenv("POSTGRES_URL")
PG_SCHEMA = os.getenv("PG_SCHEMA", "public")
AMAZONQ_API_KEY = os.getenv("AMAZONQ_API_KEY")
DEV_MODE = os.getenv("DEV_MODE", "false").lower() == "true"