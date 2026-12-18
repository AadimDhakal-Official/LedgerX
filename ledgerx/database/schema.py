"""SQL for each schema version.

Migrations are append-only: never edit an existing version's SQL once it has
shipped. Add a new version instead (see ``migrations.py``).
"""

# Version 1: foundation. Only the key/value settings table; the financial
# tables arrive in later migrations alongside the money engine.
MIGRATION_1_SQL = """
CREATE TABLE app_settings (
    key        TEXT PRIMARY KEY NOT NULL,
    value      TEXT NOT NULL,
    updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
) WITHOUT ROWID;
"""
