"""Punto de entrada: python -m mixcoatl.pipeline --config config/default.yaml"""

from __future__ import annotations

import argparse

from mixcoatl.config import load_config


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Pipeline de detección por tránsito")
    parser.add_argument("--config", default="config/default.yaml")
    args = parser.parse_args(argv)

    cfg = load_config(args.config)
    print(f"Objetivo: {cfg.target} ({cfg.mission})")
    # TODO: io -> preprocess -> search -> fit -> validate -> plots
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
