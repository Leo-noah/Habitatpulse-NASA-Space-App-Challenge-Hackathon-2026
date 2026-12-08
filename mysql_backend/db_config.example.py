"""Example MySQL configuration for local HabitatPulse development.

Copy this file to db_config.py before starting the backend.

Required environment variables:
    MYSQL_USER
    MYSQL_PASSWORD

Optional environment variables:
    MYSQL_HOST      default: 127.0.0.1
    MYSQL_PORT      default: 3306
    MYSQL_DATABASE  default: habitatpulse

An .env file is not automatically loaded.
"""

import os
from contextlib import contextmanager

import mysql.connector


def required_env(name):
    value = os.environ.get(name)
    if not value:
        raise RuntimeError(
            f"Set the {name} environment variable before running the backend."
        )
    return value


@contextmanager
def get_connection():
    connection = mysql.connector.connect(
        host=os.environ.get("MYSQL_HOST", "127.0.0.1"),
        port=int(os.environ.get("MYSQL_PORT", "3306")),
        user=required_env("MYSQL_USER"),
        password=required_env("MYSQL_PASSWORD"),
        database=os.environ.get("MYSQL_DATABASE", "habitatpulse"),
        charset="utf8mb4",
        connection_timeout=10,
        autocommit=False,
    )

    try:
        yield connection
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()
