"""Dashboard page (shell)."""

from __future__ import annotations

from PySide6.QtWidgets import QWidget

from .widgets.page_shell import EmptyState, PageShell


class DashboardPage(PageShell):
    def __init__(self, parent: QWidget | None = None):
        super().__init__(
            "Dashboard",
            "A quick overview of your balance, cash flow and budgets.",
            parent,
        )
        self.body.addWidget(
            EmptyState(
                "Dashboard is not built yet",
                "Summary cards, charts and the date-range selector arrive in Phase 6, once balances and transactions exist to show real numbers.",
            )
        )
