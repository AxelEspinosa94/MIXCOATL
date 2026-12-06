"""Búsqueda de periodo con Box Least Squares."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class BLSResult:
    period: float      # días
    t0: float          # BTJD/BKJD
    duration: float    # días
    depth: float       # flujo relativo
    snr: float


def run_bls(time, flux, period_min: float, period_max: float, durations) -> BLSResult:
    """Corre BLS y regresa el pico más significativo."""
    raise NotImplementedError
