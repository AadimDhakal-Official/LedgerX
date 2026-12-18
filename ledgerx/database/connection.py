"""SQLite connection handling."""

from __future__ import annotations

import os
import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

from ledgerx.config import PRIVATE_FILE_MODE


def connect(db_path: str | Path) -> sqlite3.Connection:
    """Open the database with LedgerX's required settings.

    * foreign keys enforced,
    * rows addressable by column name,
    * autocommit mode (``isolation_level=None``) so that transactions are
      always explicit via :func:`transaction`,
    * owner-only file permissions where supported.
    """
    path = Path(db_path)
    is_new = not path.exists()
    conn = sqlite3.connect(path, isolation_level=None)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    if is_new:
        _restrict_permissions(path)
    return conn


@contextmanager
def transaction(conn: sqlite3.Connection) -> Iterator[sqlite3.Connection]:
    """Run a block atomically: commit on success, roll back on any error."""
    conn.execute("BEGIN IMMEDIATE")
    try:
        yield conn
    except BaseException:
        conn.execute("ROLLBACK")
        raise
    else:
        conn.execute("COMMIT")


def _restrict_permissions(path: Path) -> None:
    try:
        os.chmod(path, PRIVATE_FILE_MODE)
    except OSError:
        pass
