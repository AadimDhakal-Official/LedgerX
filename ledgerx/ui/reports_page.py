"""Reports page (shell)."""

from __future__ import annotations

from PySide6.QtWidgets import QWidget

from .widgets.page_shell import EmptyState, PageShell


class ReportsPage(PageShell):
    def __init__(self, parent: QWidget | None = None):
        super().__init__(
            "Reports",
            "Spending and cash-flow analysis over any date range.",
            parent,
        )
        self.body.addWidget(
            EmptyState(
                "Reports are not built yet",
                "Category breakdowns, trends and CSV export arrive in Phases 6 and 7.",
            )
        )
