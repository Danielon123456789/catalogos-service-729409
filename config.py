import os
import psycopg2

APP_PORT = int(os.environ.get("APP_PORT", "5001"))
ENVIRONMENT = os.environ.get("ENVIRONMENT", "local")

DB_CONFIG = {
    "host": os.environ["DB_HOST"],
    "database": os.environ["DB_NAME"],
    "user": os.environ["DB_USER"],
    "password": os.environ["DB_PASSWORD"],
    "port": int(os.environ.get("DB_PORT", "5432")),
    "sslmode": os.environ.get("DB_SSLMODE", "require"),
    "options": "-c search_path=catalogos,public"
}


def get_connection():
    return psycopg2.connect(**DB_CONFIG)
