"""Database layer: connection, schema and migrations."""

from __future__ import annotations

import sqlite3
from pathlib import Path

from .connection import connect, transaction
from .migrations import (
    LATEST_VERSION,
    MigrationError,
    SchemaTooNewError,
    get_schema_version,
    migrate,
)

__all__ = [
    "LATEST_VERSION",
    "MigrationError",
    "SchemaTooNewError",
    "connect",
    "get_schema_version",
    "migrate",
    "open_database",
    "transaction",
]


def open_database(db_path: str | Path) -> sqlite3.Connection:
    """Open (creating if needed) the database and bring it up to date."""
    conn = connect(db_path)
    try:
        migrate(conn)
    except BaseException:
        conn.close()
        raise
    return conn
