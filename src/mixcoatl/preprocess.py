"""Limpieza, normalización y detrending."""

from __future__ import annotations


def clean(lc, sigma_upper: float = 4.0):
    """Quita NaN, flags de calidad y outliers hacia arriba; normaliza a mediana 1."""
    raise NotImplementedError


def detrend(lc, window_length: int = 401, mask=None):
    """Aplana la curva; `mask` permite excluir tránsitos conocidos."""
    raise NotImplementedError
