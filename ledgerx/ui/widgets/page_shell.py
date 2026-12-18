"""Shared building blocks for pages."""

from __future__ import annotations

from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout, QWidget


class Card(QFrame):
    """A rounded surface that groups related content."""

    def __init__(self, title: str | None = None, parent: QWidget | None = None):
        super().__init__(parent)
        self.setObjectName("card")
        self.layout_ = QVBoxLayout(self)
        self.layout_.setContentsMargins(20, 18, 20, 18)
        self.layout_.setSpacing(8)
        if title:
            heading = QLabel(title)
            heading.setObjectName("cardTitle")
            self.layout_.addWidget(heading)


class EmptyState(Card):
    """A clear, honest placeholder for a page whose feature is not built yet."""

    def __init__(self, title: str, message: str, parent: QWidget | None = None):
        super().__init__(title, parent)
        body = QLabel(message)
        body.setObjectName("cardBody")
        body.setWordWrap(True)
        self.layout_.addWidget(body)


class PageShell(QWidget):
    """Base page: title, subtitle and a body layout for content."""

    def __init__(self, title: str, subtitle: str, parent: QWidget | None = None):
        super().__init__(parent)
        self.setObjectName("pageRoot")
        root = QVBoxLayout(self)
        root.setContentsMargins(32, 28, 32, 24)
        root.setSpacing(6)

        self.title_label = QLabel(title)
        self.title_label.setObjectName("pageTitle")
        subtitle_label = QLabel(subtitle)
        subtitle_label.setObjectName("pageSubtitle")
        subtitle_label.setWordWrap(True)
        root.addWidget(self.title_label)
        root.addWidget(subtitle_label)
        root.addSpacing(14)

        self.body = QVBoxLayout()
        self.body.setSpacing(16)
        root.addLayout(self.body)
        root.addStretch(1)
