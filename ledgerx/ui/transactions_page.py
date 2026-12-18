"""Transactions page (shell)."""

from __future__ import annotations

from PySide6.QtWidgets import QWidget

from .widgets.page_shell import EmptyState, PageShell


class TransactionsPage(PageShell):
    def __init__(self, parent: QWidget | None = None):
        super().__init__(
            "Transactions",
            "Add, search, filter and edit your income and expenses.",
            parent,
        )
        self.body.addWidget(
            EmptyState(
                "Transactions are not built yet",
                "The income/expense forms, history, search and filters arrive in Phase 3.",
            )
        )
