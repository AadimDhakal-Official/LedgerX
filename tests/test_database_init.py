import os
import sqlite3
import stat

import pytest

from ledgerx.database import (
    LATEST_VERSION,
    MigrationError,
    SchemaTooNewError,
    connect,
    get_schema_version,
    migrate,
    open_database,
    transaction,
)
from ledgerx.database.migrations import Migration


def test_new_database_is_created_at_latest_version(tmp_path):
    conn = open_database(tmp_path / "t.db")
    assert get_schema_version(conn) == LATEST_VERSION
    tables = {r["name"] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    assert "app_settings" in tables
    conn.close()


def test_foreign_keys_are_enabled(tmp_path):
    conn = open_database(tmp_path / "t.db")
    assert conn.execute("PRAGMA foreign_keys").fetchone()[0] == 1
    conn.close()


def test_database_file_is_owner_only(tmp_path):
    path = tmp_path / "t.db"
    open_database(path).close()
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o600


def test_reopening_is_idempotent_and_keeps_data(tmp_path):
    path = tmp_path / "t.db"
    conn = open_database(path)
    conn.execute("INSERT INTO app_settings(key, value) VALUES ('theme', 'dark')")
    conn.close()

    conn = open_database(path)
    row = conn.execute("SELECT value FROM app_settings WHERE key='theme'").fetchone()
    assert row["value"] == "dark"
    assert get_schema_version(conn) == LATEST_VERSION
    conn.close()


def test_newer_schema_is_rejected_without_changes(tmp_path):
    path = tmp_path / "t.db"
    raw = sqlite3.connect(path)
    raw.execute(f"PRAGMA user_version = {LATEST_VERSION + 5}")
    raw.close()
    with pytest.raises(SchemaTooNewError):
        open_database(path)
    check = sqlite3.connect(path)
    assert check.execute("PRAGMA user_version").fetchone()[0] == LATEST_VERSION + 5
    check.close()


def test_failed_migration_rolls_back_completely(tmp_path):
    conn = connect(tmp_path / "t.db")
    good = Migration(1, "ok", "CREATE TABLE a (id INTEGER);")
    bad = Migration(2, "broken", "CREATE TABLE b (id INTEGER);\nCREATE TABLE a (id INTEGER);")
    with pytest.raises(MigrationError):
        migrate(conn, (good, bad))
    # Version 1 stays applied, version 2 left no trace (table b rolled back).
    assert get_schema_version(conn) == 1
    names = {r["name"] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    assert "a" in names and "b" not in names
    conn.close()


def test_transaction_rolls_back_on_error(tmp_path):
    conn = open_database(tmp_path / "t.db")
    with pytest.raises(RuntimeError):
        with transaction(conn):
            conn.execute("INSERT INTO app_settings(key, value) VALUES ('x', '1')")
            raise RuntimeError("boom")
    assert conn.execute("SELECT COUNT(*) FROM app_settings").fetchone()[0] == 0
    conn.close()
