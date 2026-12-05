
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, URL


# Load database credentials from .env
load_dotenv()


def create_db_engine():

    # Get database credentials
    connection_url = URL.create(
        drivername="postgresql+psycopg2",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        database=os.getenv("DB_NAME")
    )

    # Create database engine
    engine = create_engine(connection_url)

    return engine
