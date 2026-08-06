"""Database connection.

One function, one job: hand back a connection to Postgres.

The connection details come from the DATABASE_URL environment variable so that the
same code runs unchanged on your laptop, in a container, and on a server. That is the
only reason it isn't hardcoded — you will use this later.
"""

import os

import psycopg
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://enrollment:enrollment@localhost:5432/enrollment",
)


def get_connection():
    """Open a connection to Postgres. Rows come back as dictionaries."""
    return psycopg.connect(DATABASE_URL, row_factory=psycopg.rows.dict_row)
