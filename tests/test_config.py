from pathlib import Path

import pytest

from mixcoatl.config import load_config


def test_default_config_loads():
    cfg = load_config(Path(__file__).parents[1] / "config" / "default.yaml")
    assert cfg.target and cfg.mission


def test_missing_fields_raise(tmp_path):
    bad = tmp_path / "bad.yaml"
    bad.write_text("cadence: long\n", encoding="utf-8")
    with pytest.raises(ValueError):
        load_config(bad)
