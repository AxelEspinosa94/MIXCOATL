"""Búsqueda y descarga de curvas de luz (lightkurve), con caché local."""

from __future__ import annotations


def search_lightcurves(target: str, mission: str, cadence: str = "long", sectors=None):
    """Busca curvas de luz disponibles en MAST."""
    raise NotImplementedError


def download_lightcurve(target: str, mission: str, cache_dir: str, **kwargs):
    """Descarga y une (stitch) las curvas de luz, usando caché en `cache_dir`."""
    raise NotImplementedError
