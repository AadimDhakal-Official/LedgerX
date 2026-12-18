"""Savings Goals page (shell)."""

from __future__ import annotations

from PySide6.QtWidgets import QWidget

from .widgets.page_shell import EmptyState, PageShell


class SavingsPage(PageShell):
    def __init__(self, parent: QWidget | None = None):
        super().__init__(
            "Savings Goals",
            "Earmark part of your balance for goals without spending it.",
            parent,
        )
        self.body.addWidget(
            EmptyState(
                "Savings goals are not built yet",
                "Goals with dated contributions and withdrawals arrive in Phase 5.",
            )
        )
