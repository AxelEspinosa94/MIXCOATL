"""Figuras del pipeline."""

from __future__ import annotations


def plot_raw_vs_flat(lc_raw, lc_flat, out_path):
    raise NotImplementedError


def plot_periodogram(periods, power, best_period, out_path):
    raise NotImplementedError


def plot_folded(phase, flux, model=None, out_path=None):
    raise NotImplementedError
