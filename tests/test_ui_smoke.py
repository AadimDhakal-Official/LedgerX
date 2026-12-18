import pytest

pytest.importorskip("PySide6")

from PySide6.QtWidgets import QApplication

from ledgerx.config import resolve_paths
from ledgerx.database import open_database
from ledgerx.ui.main_window import MIN_HEIGHT, MIN_WIDTH, MainWindow
from ledgerx.ui.theme import PALETTES, apply_theme

EXPECTED_PAGES = [
    "Dashboard", "Transactions", "Budgets", "Savings Goals",
    "Reports", "Categories", "Settings",
]


@pytest.fixture(scope="module")
def qapp():
    return QApplication.instance() or QApplication([])


@pytest.fixture()
def window(qapp, tmp_path):
    paths = resolve_paths({"HOME": str(tmp_path)})
    paths.data_dir.mkdir(parents=True)
    conn = open_database(paths.db_path)
    apply_theme(qapp, "dark")
    win = MainWindow(paths, conn)
    yield win
    win.close()
    conn.close()


def test_sidebar_lists_all_pages_in_order(window):
    assert [b.text() for b in window.nav_buttons] == EXPECTED_PAGES
    assert window.stack.count() == len(EXPECTED_PAGES)


def test_starts_on_dashboard(window):
    assert window.stack.currentIndex() == 0
    assert window.nav_buttons[0].isChecked()


def test_clicking_navigation_switches_pages(window):
    for index, button in enumerate(window.nav_buttons):
        button.click()
        assert window.stack.currentIndex() == index
        assert button.isChecked()


def test_navigate_to_ignores_out_of_range(window):
    window.navigate_to(3)
    window.navigate_to(99)
    assert window.stack.currentIndex() == 3


def test_minimum_window_size(window):
    assert window.minimumWidth() == MIN_WIDTH
    assert window.minimumHeight() == MIN_HEIGHT


@pytest.mark.parametrize("name", sorted(PALETTES))
def test_both_themes_apply(qapp, name):
    assert apply_theme(qapp, name).name == name
    assert qapp.styleSheet()
