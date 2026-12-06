"""Carga y validación de la configuración del pipeline."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import yaml


@dataclass(frozen=True)
class Config:
    target: str
    mission: str
    cadence: str = "long"
    sectors: list[int] | None = None
    preprocess: dict = field(default_factory=dict)
    search: dict = field(default_factory=dict)
    fit: dict = field(default_factory=dict)
    paths: dict = field(default_factory=dict)


def load_config(path: str | Path) -> Config:
    """Lee un YAML y regresa un Config. Falla si faltan campos obligatorios."""
    data = yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}
    missing = [k for k in ("target", "mission") if k not in data]
    if missing:
        raise ValueError(f"Faltan campos en la config: {', '.join(missing)}")
    return Config(**data)
