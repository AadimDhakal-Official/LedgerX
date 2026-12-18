"""Categories page (shell)."""

from __future__ import annotations

from PySide6.QtWidgets import QWidget

from .widgets.page_shell import EmptyState, PageShell


class CategoriesPage(PageShell):
    def __init__(self, parent: QWidget | None = None):
        super().__init__(
            "Categories",
            "Manage income and expense categories.",
            parent,
        )
        self.body.addWidget(
            EmptyState(
                "Categories are not built yet",
                "Category management arrives in Phase 3 together with transactions.",
            )
        )
