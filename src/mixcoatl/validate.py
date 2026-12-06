"""Comparación contra el NASA Exoplanet Archive."""

from __future__ import annotations


def query_archive(planet_name: str) -> dict:
    """Consulta parámetros publicados con astroquery."""
    raise NotImplementedError


def compare(fit, published: dict):
    """Tabla parámetro / propio / publicado / error relativo."""
    raise NotImplementedError
