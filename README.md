# LedgerX

A local-first personal finance and expense tracker for a single user on Linux.
All transactions are entered manually. There is no bank connection, cloud
sync, or network access. Currency is the Nepalese Rupee (NPR, Rs).

> **Status: Phase 1 of 7 complete (project foundation).** The window,
> navigation, theme, configuration and database initialization work. The
> finance features arrive in the later phases listed below. Pages that are not
> built yet say so plainly instead of showing fake numbers or dead controls.

## Overview

LedgerX answers: where does my money go, how much do I earn and spend, how
much do I have available, and how much have I earmarked for savings goals?

## Features

| Area | Status |
|---|---|
| App shell, sidebar navigation (Ctrl+1..7), dark/light themes | Done (Phase 1) |
| Config paths (XDG), private permissions, versioned SQLite migrations | Done (Phase 1) |
| Exact money engine (paisa/`Decimal`), opening balance, adjustments | Phase 2 |
| Income/expense entry, history, search, filters, categories | Phase 3 |
| Monthly overall and per-category budgets | Phase 4 |
| Savings goals with contribution/withdrawal history | Phase 5 |
| Dashboard, charts, reports, date ranges | Phase 6 |
| Backup/restore, CSV export, polish | Phase 7 |

## Pages

Dashboard, Transactions, Budgets, Savings Goals, Reports, Categories, Settings.
Today only **Settings** has content (read-only About and data-storage info).

## Technology stack

Python 3, PySide6 (Qt Widgets), SQLite via `sqlite3`, `Decimal` for money.
Matplotlib will be added in Phase 6 for charts. No web frontend, server, or
external API.

## Arch Linux setup

```bash
sudo pacman -S --needed python python-pip xcb-util-cursor
```

(`xcb-util-cursor` is needed by Qt's X11 plugin; Wayland sessions such as
Hyprland use Qt's Wayland plugin. If it is missing, also install
`qt6-wayland`.)

## Python virtual environment and dependencies

```bash
cd LedgerX
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt        # run the app
pip install -r requirements-dev.txt    # also install test tools
```

## Running LedgerX

```bash
source .venv/bin/activate
python main.py
```

Run it as your normal user; LedgerX refuses to start as root. A desktop
launcher (so no terminal is needed) is planned for Phase 7.

## Database location

* Database: `~/.local/share/ledgerx/ledgerx.db`
* Preferences: `~/.config/ledgerx/`

`XDG_DATA_HOME` / `XDG_CONFIG_HOME` are respected, and `LEDGERX_DATA_DIR` /
`LEDGERX_CONFIG_DIR` override both. Directories are created `0700` and the
database `0600`. Nothing is stored in the source tree.

## Backup and restore

Arrives in Phase 7 (safe SQLite backup API, validation, and a safety copy
before any restore). Until then, close LedgerX and copy the database file.
Backups contain sensitive financial data; never commit or upload them.

## Financial calculation definitions

Implemented in Phase 2 (centralized in `services/finance_service.py`):

* `Current balance = Opening balance + Income - Expenses + Net balance adjustments`
* `Available balance = Current balance - Active savings allocations`
* `Net cash flow (period) = Income in period - Expenses in period`
* `Budget remaining = Budget limit - Eligible expenses in the budget period`
* `Savings goal remaining = Target amount - Current allocated amount`
* `Savings rate = (Income - Expenses) / Income x 100` (unavailable when income is zero)

Savings allocations are earmarks of money already in the balance. They are
never income or expenses and never change the total balance. Money is stored
as integer paisa; `float` is never used.

## Testing

```bash
source .venv/bin/activate
python -m pytest
```

UI tests run headless (`QT_QPA_PLATFORM=offscreen`). Tests use temporary
databases and fictional data only.

## Known limitations

* Only the foundation exists; financial features are not implemented yet.
* Single combined balance, no multiple accounts, NPR only.
* Theme switching UI is not exposed yet (dark theme is the default).
