"""Application configuration: names and on-disk locations.

Data (the SQLite database) lives under the XDG data directory and
preferences under the XDG config directory. Nothing is ever stored in the
source tree. ``LEDGERX_DATA_DIR`` / ``LEDGERX_CONFIG_DIR`` override the
locations (used by tests and for portable setups).
"""

from __future__ import annotations

import os
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

APP_NAME = "LedgerX"
APP_SLUG = "ledgerx"
DB_FILENAME = "ledgerx.db"
SETTINGS_FILENAME = "preferences.json"

# Directories and files are private to the owner (rwx------ / rw-------).
PRIVATE_DIR_MODE = 0o700
PRIVATE_FILE_MODE = 0o600


@dataclass(frozen=True)
class AppPaths:
    """Resolved filesystem locations used by the application."""

    data_dir: Path
    config_dir: Path

    @property
    def db_path(self) -> Path:
        return self.data_dir / DB_FILENAME

    @property
    def settings_path(self) -> Path:
        return self.config_dir / SETTINGS_FILENAME


def resolve_paths(env: Mapping[str, str] | None = None) -> AppPaths:
    """Work out data/config directories from the environment (XDG aware)."""
    env = os.environ if env is None else env
    home = Path(env.get("HOME") or Path.home())

    def pick(override: str, xdg_var: str, fallback: Path) -> Path:
        explicit = env.get(override)
        if explicit:
            return Path(explicit).expanduser()
        xdg = env.get(xdg_var)
        base = Path(xdg).expanduser() if xdg else fallback
        return base / APP_SLUG

    return AppPaths(
        data_dir=pick("LEDGERX_DATA_DIR", "XDG_DATA_HOME", home / ".local" / "share"),
        config_dir=pick("LEDGERX_CONFIG_DIR", "XDG_CONFIG_HOME", home / ".config"),
    )


def ensure_directories(paths: AppPaths) -> None:
    """Create the data and config directories with owner-only permissions."""
    for directory in (paths.data_dir, paths.config_dir):
        directory.mkdir(parents=True, exist_ok=True)
        try:
            os.chmod(directory, PRIVATE_DIR_MODE)
        except OSError:
            # Some filesystems do not support POSIX permissions; not fatal.
            pass
