"""Budgets page (shell)."""

from __future__ import annotations

from PySide6.QtWidgets import QWidget

from .widgets.page_shell import EmptyState, PageShell


class BudgetsPage(PageShell):
    def __init__(self, parent: QWidget | None = None):
        super().__init__(
            "Budgets",
            "Monthly spending budgets, overall and by category.",
            parent,
        )
        self.body.addWidget(
            EmptyState(
                "Budgets are not built yet",
                "Monthly budgets and progress indicators arrive in Phase 4.",
            )
        )
