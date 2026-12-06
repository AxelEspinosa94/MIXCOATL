# MIXCOATL (Milky-way and eXoplanet Characterization through Orbital Analysis and Transit Learning)

Pipeline en Python para detectar exoplanetas por el método de tránsito a partir de curvas de luz públicas de **Kepler** y **TESS**: descarga, limpieza, búsqueda de periodo con BLS, ajuste del modelo de tránsito y validación contra valores publicados.

> Estado: en desarrollo (MVP). El avance se lleva en los [issues](../../issues) y milestones del repo.

## ¿Qué es un tránsito?

Cuando un planeta pasa frente a su estrella, bloquea una fracción pequeña de su luz. La curva de luz muestra entonces una caída periódica cuya profundidad es aproximadamente

$$
\delta ≈ (R_{p} / R_{★})^{2}
$$

De la forma y la repetición de esa caída se obtienen el periodo orbital, el radio relativo del planeta y la geometría de la órbita. Más detalle en [`docs/theory.md`](docs/theory.md).

## Pipeline

```
curva cruda ─► limpieza ─► detrending ─► BLS ─► plegado ─► ajuste (batman) ─► validación
 (lightkurve)   (σ-clip)     (flatten)   (periodo,        (Rp/R★, a/R★,      (NASA Exoplanet
                                          t0, duración)    inclinación)        Archive)
```

| Etapa | Módulo | Herramienta |
| --- | --- | --- |
| Descarga y caché | `exotransit.io` | `lightkurve` |
| Limpieza y detrending | `exotransit.preprocess` | `lightkurve`, `numpy` |
| Búsqueda de periodo | `exotransit.search` | `astropy.timeseries.BoxLeastSquares` |
| Ajuste del tránsito | `exotransit.fit` | `batman`, `scipy.optimize` |
| Validación | `exotransit.validate` | `astroquery` (NASA Exoplanet Archive) |
| Figuras | `exotransit.plots` | `matplotlib` |

## Instalación

Requiere Python 3.12 y un compilador de C (para `batman-package`).

```bash
git clone https://github.com/AxelEspinosa94/MIXCOATL.git
cd MIXCOATL
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

Para incertidumbres con MCMC: `pip install -e ".[dev,mcmc]"`.

## Uso

1. Ajusta el objetivo en `config/default.yaml` (sistema, misión, sectores).
2. Corre el pipeline:

```bash
python -m mixcoatl.pipeline --config config/default.yaml
```

Las curvas descargadas se guardan en `data/raw/` y las figuras en `outputs/figures/`. Ninguna de las dos carpetas se versiona.

## Estructura

```
MIXCOATL/
├── config/default.yaml        # objetivo y parámetros del pipeline
├── src/mixcoatl/
│   ├── config.py              # carga y validación de la config
│   ├── io.py                  # búsqueda y descarga de curvas de luz
│   ├── preprocess.py          # limpieza, normalización, detrending
│   ├── search.py              # BLS
│   ├── fit.py                 # modelo de tránsito y ajuste
│   ├── validate.py            # comparación con valores publicados
│   ├── plots.py               # figuras
│   └── pipeline.py            # punto de entrada (CLI)
├── tests/                     # pytest; fixtures con tránsitos sintéticos
├── notebooks/                 # demo de punta a punta
├── docs/theory.md             # física y métodos
├── data/{raw,processed}/      # no versionado
└── outputs/figures/           # no versionado
```

## Tests

```bash
pytest                    # todo excepto lo marcado 'network' en CI
pytest -m "not network"   # sin conexión a internet
```

- `@pytest.mark.pending`: funcionalidad aún no implementada; se reporta como xfail hasta que se activa.
- `@pytest.mark.network`: necesita acceso a MAST o al NASA Exoplanet Archive.

La validación principal es un test de **inyección y recuperación**: se inyecta un tránsito sintético con parámetros conocidos en ruido gaussiano y se verifica que el pipeline recupera periodo y Rp/R★ dentro de la tolerancia.

## Resultados

_Pendiente: figuras (curva cruda vs. aplanada, periodograma, curva plegada con modelo) y tabla de validación contra el NASA Exoplanet Archive._

## Flujo de trabajo

- Ramas `feature/*` → PR a `dev` → `qa` → `main`. No hay push directo a `main`.
- CI (GitHub Actions) corre `ruff` y `pytest` en cada PR.

## Referencias

- [lightkurve](https://lightkurve.github.io/lightkurve/)
- [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/)
- [batman](https://lkreidberg.github.io/batman/docs/html/index.html)
- Kovács, Zucker & Mazeh (2002). *A box-fitting algorithm in the search for periodic transits.* A&A 391, 369.
- Mandel & Agol (2002). *Analytic light curves for planetary transit searches.* ApJ 580, L171.