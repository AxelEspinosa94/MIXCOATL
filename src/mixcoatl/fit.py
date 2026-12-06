"""Ajuste del modelo de tránsito (Mandel-Agol vía batman)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TransitFit:
    t0: float
    period: float
    rp_rs: float       # Rp/R★
    a_rs: float        # a/R★
    inc: float         # grados
    chi2_red: float


def transit_model(time, t0, period, rp_rs, a_rs, inc, ld_coeffs):
    """Evalúa el modelo de batman en `time`."""
    raise NotImplementedError


def fit_transit(time, flux, flux_err, initial, ld_coeffs) -> TransitFit:
    """Ajuste por mínimos cuadrados con scipy.optimize."""
    raise NotImplementedError
