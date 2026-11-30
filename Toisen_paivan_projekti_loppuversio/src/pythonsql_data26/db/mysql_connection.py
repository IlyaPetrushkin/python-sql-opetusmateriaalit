import os
from pathlib import Path

import mysql.connector
from dotenv import load_dotenv
from mysql.connector.connection import MySQLConnection


PROJECT_ROOT = Path(__file__).resolve().parents[3]


def get_connection() -> MySQLConnection:
    load_dotenv(PROJECT_ROOT / ".env")

    required_settings = ("MYSQL_USER", "MYSQL_PASSWORD", "MYSQL_DATABASE")
    missing_settings = [
        setting for setting in required_settings if not os.getenv(setting)
    ]
    if missing_settings:
        missing = ", ".join(missing_settings)
        raise ValueError(
            f"Puuttuvat MySQL-asetukset: {missing}. "
            "Luo projektin juureen .env-tiedosto .env.example-pohjasta."
        )

    port = os.getenv("MYSQL_PORT", "3306")
    try:
        mysql_port = int(port)
    except ValueError as error:
        raise ValueError("MYSQL_PORT-asetuksen pitää olla kokonaisluku.") from error

    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "127.0.0.1"),
        port=mysql_port,
        user=os.environ["MYSQL_USER"],
        password=os.environ["MYSQL_PASSWORD"],
        database=os.environ["MYSQL_DATABASE"],
    )
