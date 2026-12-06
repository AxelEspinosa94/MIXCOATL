"""Fixtures compartidas y manejo del marcador `pending`."""

from __future__ import annotations

import numpy as np
import pytest


def pytest_collection_modifyitems(config, items):
    for item in items:
        if item.get_closest_marker("pending"):
            item.add_marker(pytest.mark.xfail(reason="pending", strict=False))


@pytest.fixture
def synthetic_transit():
    """Curva sintética con tránsitos de caja: P=3.0 d, profundidad=0.01, duración=0.12 d."""
    rng = np.random.default_rng(42)
    period, t0, depth, duration = 3.0, 0.5, 0.01, 0.12
    time = np.arange(0.0, 27.0, 2.0 / 60 / 24)  # 27 días, cadencia de 2 min
    phase = ((time - t0 + 0.5 * period) % period) - 0.5 * period
    flux = np.ones_like(time)
    flux[np.abs(phase) < duration / 2] -= depth
    flux += rng.normal(0.0, 1e-3, time.size)
    return {"time": time, "flux": flux, "period": period, "t0": t0,
            "depth": depth, "duration": duration}
