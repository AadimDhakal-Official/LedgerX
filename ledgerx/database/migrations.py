"""Versioned, transactional schema migrations.

The schema version is stored in SQLite's ``PRAGMA user_version``. Each
migration runs inside its own transaction together with the version bump, so
a failing migration rolls back completely and leaves existing data untouched.
"""

from __future__ import annotations

import sqlite3
from dataclasses import dataclass

from .connection import transaction
from .schema import MIGRATION_1_SQL


class MigrationError(RuntimeError):
    """Raised when the database cannot be brought to the current schema."""


class SchemaTooNewError(MigrationError):
    """The database was created by a newer LedgerX than this one."""


@dataclass(frozen=True)
class Migration:
    version: int
    description: str
    sql: str


MIGRATIONS: tuple[Migration, ...] = (
    Migration(1, "Create app_settings", MIGRATION_1_SQL),
)

LATEST_VERSION = MIGRATIONS[-1].version


def get_schema_version(conn: sqlite3.Connection) -> int:
    return int(conn.execute("PRAGMA user_version").fetchone()[0])


def migrate(
    conn: sqlite3.Connection,
    migrations: tuple[Migration, ...] = MIGRATIONS,
) -> int:
    """Apply any pending migrations and return the resulting version."""
    latest = migrations[-1].version
    current = get_schema_version(conn)
    if current > latest:
        raise SchemaTooNewError(
            f"This database uses schema version {current}, but this copy of "
            f"LedgerX only understands up to version {latest}. Update LedgerX "
            "instead of opening the file with an older version."
        )

    for migration in migrations:
        if migration.version <= current:
            continue
        try:
            with transaction(conn):
                # executescript() would commit implicitly, so split by hand
                # and run each statement inside our explicit transaction.
                for statement in _split_statements(migration.sql):
                    conn.execute(statement)
                # user_version is part of the transaction and rolls back too.
                conn.execute(f"PRAGMA user_version = {int(migration.version)}")
        except sqlite3.Error as exc:
            raise MigrationError(
                f"Migration {migration.version} ({migration.description}) "
                f"failed and was rolled back: {exc}"
            ) from exc
    return get_schema_version(conn)


def _split_statements(sql: str) -> list[str]:
    """Split a migration script into complete statements."""
    statements: list[str] = []
    buffer = ""
    for line in sql.splitlines(keepends=True):
        buffer += line
        if sqlite3.complete_statement(buffer):
            statements.append(buffer.strip())
            buffer = ""
    if buffer.strip():
        raise MigrationError("Migration SQL ends with an incomplete statement.")
    return statements
