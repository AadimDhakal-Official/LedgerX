import os
import stat

from ledgerx.config import APP_SLUG, ensure_directories, resolve_paths


def test_defaults_follow_xdg_layout(tmp_path):
    paths = resolve_paths({"HOME": str(tmp_path)})
    assert paths.data_dir == tmp_path / ".local" / "share" / APP_SLUG
    assert paths.config_dir == tmp_path / ".config" / APP_SLUG
    assert paths.db_path.parent == paths.data_dir


def test_xdg_variables_are_respected(tmp_path):
    env = {
        "HOME": str(tmp_path),
        "XDG_DATA_HOME": str(tmp_path / "data"),
        "XDG_CONFIG_HOME": str(tmp_path / "cfg"),
    }
    paths = resolve_paths(env)
    assert paths.data_dir == tmp_path / "data" / APP_SLUG
    assert paths.config_dir == tmp_path / "cfg" / APP_SLUG


def test_explicit_overrides_win(tmp_path):
    env = {
        "HOME": str(tmp_path),
        "XDG_DATA_HOME": str(tmp_path / "ignored"),
        "LEDGERX_DATA_DIR": str(tmp_path / "mine"),
        "LEDGERX_CONFIG_DIR": str(tmp_path / "mycfg"),
    }
    paths = resolve_paths(env)
    assert paths.data_dir == tmp_path / "mine"
    assert paths.config_dir == tmp_path / "mycfg"


def test_ensure_directories_creates_private_dirs(tmp_path):
    paths = resolve_paths({"HOME": str(tmp_path)})
    ensure_directories(paths)
    for directory in (paths.data_dir, paths.config_dir):
        assert directory.is_dir()
        assert stat.S_IMODE(os.stat(directory).st_mode) == 0o700
    ensure_directories(paths)  # idempotent
