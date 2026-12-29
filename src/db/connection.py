import psycopg

from src import config

def _connect(user: str, password: str) -> psycopg.Connection:
    return psycopg.connect(
        host=config.DB_HOST,
        port=config.DB_PORT,
        dbname=config.DB_NAME,
        user=user,
        password=password
    )

def get_connection() -> psycopg.Connection:
    return _connect(config.DB_USER, config.DB_PASSWORD)

def get_reader_connection() -> psycopg.Connection:
    return _connect(config.DB_READER_USER, config.DB_READER_PASSWORD)