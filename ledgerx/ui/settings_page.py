"""Settings page.

Phase 1 only shows read-only About / data-storage information. Interactive
settings are added together with the features they control, so that no
control ever exists without working behaviour.
"""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QGridLayout, QLabel, QWidget

from ledgerx import __version__
from ledgerx.config import APP_NAME, AppPaths

from .widgets.page_shell import Card, PageShell


class SettingsPage(PageShell):
    def __init__(self, paths: AppPaths, schema_version: int, parent: QWidget | None = None):
        super().__init__(
            "Settings",
            "About LedgerX and where your data is stored.",
            parent,
        )

        about = Card("About")
        grid = QGridLayout()
        grid.setHorizontalSpacing(24)
        grid.setVerticalSpacing(8)
        rows = [
            ("Application", f"{APP_NAME} {__version__}"),
            ("Database schema version", str(schema_version)),
            ("Database file", str(paths.db_path)),
            ("Preferences folder", str(paths.config_dir)),
            ("Currency", "Nepalese Rupee (NPR, Rs)"),
        ]
        for row, (key, value) in enumerate(rows):
            key_label = QLabel(key)
            key_label.setObjectName("infoKey")
            value_label = QLabel(value)
            value_label.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
            grid.addWidget(key_label, row, 0)
            grid.addWidget(value_label, row, 1)
        grid.setColumnStretch(1, 1)
        about.layout_.addLayout(grid)
        self.body.addWidget(about)

        privacy = Card("Your data stays on this computer")
        note = QLabel(
            "LedgerX never uses the network. All records live in the local "
            "database file shown above, readable only by your user account. "
            "Balances reflect what you have entered into LedgerX, not a live "
            "bank balance."
        )
        note.setObjectName("cardBody")
        note.setWordWrap(True)
        privacy.layout_.addWidget(note)
        self.body.addWidget(privacy)
