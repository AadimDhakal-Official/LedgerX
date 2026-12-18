"""Application theming. Dark is the default; a light palette is provided."""

from __future__ import annotations

from dataclasses import dataclass

from PySide6.QtWidgets import QApplication


@dataclass(frozen=True)
class Palette:
    name: str
    background: str
    surface: str
    sidebar: str
    border: str
    text: str
    muted: str
    accent: str
    accent_text: str
    hover: str
    positive: str  # income
    negative: str  # expense


DARK = Palette(
    name="dark",
    background="#14161a",
    surface="#1c1f26",
    sidebar="#101216",
    border="#2a2e37",
    text="#e6e8ec",
    muted="#98a0ad",
    accent="#5b8def",
    accent_text="#ffffff",
    hover="#232733",
    positive="#3fb97f",
    negative="#ef5b5b",
)

LIGHT = Palette(
    name="light",
    background="#f4f5f7",
    surface="#ffffff",
    sidebar="#e9ebef",
    border="#d5d9e0",
    text="#1b1e24",
    muted="#5d6573",
    accent="#2f6fe0",
    accent_text="#ffffff",
    hover="#dde1e8",
    positive="#1d8a57",
    negative="#c93a3a",
)

PALETTES = {"dark": DARK, "light": LIGHT}
DEFAULT_THEME = "dark"


def build_stylesheet(p: Palette) -> str:
    return f"""
* {{ font-size: 14px; }}
QMainWindow, QWidget#pageRoot {{ background: {p.background}; color: {p.text}; }}
QWidget {{ color: {p.text}; }}
QToolTip {{
    background: {p.surface}; color: {p.text};
    border: 1px solid {p.border}; padding: 4px 6px;
}}

QFrame#sidebar {{ background: {p.sidebar}; border-right: 1px solid {p.border}; }}
QLabel#brand {{ font-size: 20px; font-weight: 700; padding: 6px 12px 2px 12px; }}
QLabel#brandTagline {{ color: {p.muted}; font-size: 12px; padding: 0 12px 14px 12px; }}
QLabel#sidebarFooter {{ color: {p.muted}; font-size: 12px; padding: 8px 12px; }}

QPushButton#navButton {{
    text-align: left; padding: 10px 14px; margin: 1px 8px;
    border: none; border-radius: 8px; background: transparent; color: {p.muted};
}}
QPushButton#navButton:hover {{ background: {p.hover}; color: {p.text}; }}
QPushButton#navButton:checked {{
    background: {p.accent}; color: {p.accent_text}; font-weight: 600;
}}
QPushButton#navButton:focus {{ border: 1px solid {p.accent}; }}

QLabel#pageTitle {{ font-size: 26px; font-weight: 700; }}
QLabel#pageSubtitle {{ color: {p.muted}; font-size: 14px; }}

QFrame#card {{
    background: {p.surface}; border: 1px solid {p.border}; border-radius: 12px;
}}
QLabel#cardTitle {{ font-size: 16px; font-weight: 600; }}
QLabel#cardBody {{ color: {p.muted}; }}
QLabel#infoKey {{ color: {p.muted}; }}

QStatusBar {{ background: {p.sidebar}; color: {p.muted}; border-top: 1px solid {p.border}; }}
QMessageBox {{ background: {p.surface}; }}
"""


def apply_theme(app: QApplication, name: str = DEFAULT_THEME) -> Palette:
    """Apply the named theme application-wide and return its palette."""
    palette = PALETTES.get(name, PALETTES[DEFAULT_THEME])
    app.setStyle("Fusion")
    app.setStyleSheet(build_stylesheet(palette))
    return palette
