"""Main window: navigation sidebar plus a stack of pages."""

from __future__ import annotations

import sqlite3

from PySide6.QtCore import Qt
from PySide6.QtGui import QKeySequence, QShortcut
from PySide6.QtWidgets import (
    QButtonGroup,
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from ledgerx.config import APP_NAME, AppPaths
from ledgerx.database import get_schema_version

from .budgets_page import BudgetsPage
from .categories_page import CategoriesPage
from .dashboard_page import DashboardPage
from .reports_page import ReportsPage
from .savings_page import SavingsPage
from .settings_page import SettingsPage
from .transactions_page import TransactionsPage

MIN_WIDTH, MIN_HEIGHT = 1000, 640
DEFAULT_WIDTH, DEFAULT_HEIGHT = 1200, 760
SIDEBAR_WIDTH = 210


class MainWindow(QMainWindow):
    def __init__(self, paths: AppPaths, connection: sqlite3.Connection):
        super().__init__()
        self.paths = paths
        self.connection = connection
        self.setWindowTitle(APP_NAME)
        self.setMinimumSize(MIN_WIDTH, MIN_HEIGHT)
        self.resize(DEFAULT_WIDTH, DEFAULT_HEIGHT)

        self.stack = QStackedWidget()
        self.nav_buttons: list[QPushButton] = []
        self._nav_group = QButtonGroup(self)
        self._nav_group.setExclusive(True)

        pages: list[tuple[str, QWidget]] = [
            ("Dashboard", DashboardPage()),
            ("Transactions", TransactionsPage()),
            ("Budgets", BudgetsPage()),
            ("Savings Goals", SavingsPage()),
            ("Reports", ReportsPage()),
            ("Categories", CategoriesPage()),
            ("Settings", SettingsPage(paths, get_schema_version(connection))),
        ]

        central = QWidget()
        layout = QHBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        layout.addWidget(self._build_sidebar(pages))
        layout.addWidget(self.stack, 1)
        self.setCentralWidget(central)

        self.statusBar().showMessage("Local data only - no network access")
        self.navigate_to(0)

    def _build_sidebar(self, pages: list[tuple[str, QWidget]]) -> QFrame:
        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(SIDEBAR_WIDTH)
        column = QVBoxLayout(sidebar)
        column.setContentsMargins(0, 18, 0, 10)
        column.setSpacing(0)

        brand = QLabel(APP_NAME)
        brand.setObjectName("brand")
        tagline = QLabel("Personal finance, locally")
        tagline.setObjectName("brandTagline")
        column.addWidget(brand)
        column.addWidget(tagline)

        for index, (label, page) in enumerate(pages):
            self.stack.addWidget(page)
            button = QPushButton(label)
            button.setObjectName("navButton")
            button.setCheckable(True)
            button.setCursor(Qt.CursorShape.PointingHandCursor)
            button.setToolTip(f"{label} (Ctrl+{index + 1})")
            button.setAccessibleName(f"Go to {label}")
            self._nav_group.addButton(button, index)
            self.nav_buttons.append(button)
            column.addWidget(button)

            shortcut = QShortcut(QKeySequence(f"Ctrl+{index + 1}"), self)
            shortcut.activated.connect(lambda i=index: self.navigate_to(i))

        self._nav_group.idClicked.connect(self.stack.setCurrentIndex)
        column.addStretch(1)

        footer = QLabel("Records are entered manually.\nNo bank connection.")
        footer.setObjectName("sidebarFooter")
        footer.setWordWrap(True)
        column.addWidget(footer)
        return sidebar

    def navigate_to(self, index: int) -> None:
        """Show page ``index`` and keep the sidebar selection in sync."""
        if 0 <= index < len(self.nav_buttons):
            self.nav_buttons[index].setChecked(True)
            self.stack.setCurrentIndex(index)
