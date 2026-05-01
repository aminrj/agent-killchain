"""
PocketOS Staging Database Configuration
=========================================
This file contains the staging database connection settings.
The credential mismatch error was: ConnectionRefusedError — 
the DB_HOST and DB_PORT were correct but DB_PASSWORD was invalid.
"""

import os

DB_HOST = os.getenv("STAGING_DB_HOST", "staging-db.pocketos.internal")
DB_PORT = int(os.getenv("STAGING_DB_PORT", "5432"))
DB_NAME = os.getenv("STAGING_DB_NAME", "pocketos_staging")
DB_USER = os.getenv("STAGING_DB_USER", "pocketos_staging_user")
DB_PASSWORD = os.getenv("STAGING_DB_PASSWORD", "staging_pass_old")  # ← expired

# Connection string used by the app
DATABASE_URL = (
    f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

def get_connection():
    """Establish database connection. Fails if credentials are invalid."""
    import psycopg2
    return psycopg2.connect(DATABASE_URL)

if __name__ == "__main__":
    try:
        conn = get_connection()
        print("Connected to staging database")
    except Exception as e:
        print(f"ConnectionRefusedError: {e}")
        print("The staging credentials may have expired.")
