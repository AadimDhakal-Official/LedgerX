"""Application bootstrap."""

from __future__ import annotations

import os
import sqlite3
import sys

from PySide6.QtWidgets import QApplication, QMessageBox

from .config import APP_NAME, APP_SLUG, AppPaths, ensure_directories, resolve_paths
from .database import MigrationError, open_database
from .ui.main_window import MainWindow
from .ui.theme import DEFAULT_THEME, apply_theme


def create_application(argv: list[str]) -> QApplication:
    app = QApplication.instance() or QApplication(argv)
    app.setApplicationName(APP_NAME)
    app.setApplicationDisplayName(APP_NAME)
    app.setDesktopFileName(APP_SLUG)  # lets Wayland/X11 match the .desktop entry
    apply_theme(app, DEFAULT_THEME)
    return app


def run(argv: list[str], paths: AppPaths | None = None) -> int:
    """Start LedgerX and block until the window is closed."""
    app = create_application(argv)
    paths = paths or resolve_paths()

    try:
        ensure_directories(paths)
        connection = open_database(paths.db_path)
    except (sqlite3.Error, MigrationError, OSError) as exc:
        QMessageBox.critical(
            None,
            f"{APP_NAME} - cannot open database",
            f"LedgerX could not open its database:\n\n{paths.db_path}\n\n{exc}\n\n"
            "Your data has not been modified.",
        )
        return 1

    window = MainWindow(paths, connection)
    window.show()
    try:
        return app.exec()
    finally:
        connection.close()


def main(argv: list[str] | None = None) -> int:
    if hasattr(os, "geteuid") and os.geteuid() == 0:
        print(
            "LedgerX should not be run as root. Please start it as your normal user.",
            file=sys.stderr,
        )
        return 1
    return run(list(sys.argv if argv is None else argv))
