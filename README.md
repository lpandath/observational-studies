# Interoperable and Explainable AI for PV and Wind

Observational Studies 

Two linked empirical studies on explainable AI for renewable energy data, targeting both the course and a joint paper submission.

## Projects

- **Project 1 (PV):** anomaly detection and explanation stability across two photovoltaic datasets — University of Cyprus PV digital twin and a synthetic PV anomaly benchmark.
- **Project 2 (Wind):** turbine underperformance, alarm prediction, and upgrade effects across Hill of Towie and CARE-to-Compare SCADA datasets.

Both projects share a canonical interoperability schema (`schema/`).

## Structure

```
schema/          canonical data model and dataset mapping manifests
notebooks/       DAG and EDA notebooks
presentation/    slide outlines
data/raw/        datasets (not tracked)
```

## Presentation

Open `presentation/slides.html` directly in a browser — no build step needed.

```bash
open presentation/slides.html        # macOS
xdg-open presentation/slides.html   # Linux
```

Navigate with arrow keys or click the on-screen controls. Use `F` for fullscreen, `S` for speaker notes, `Esc` to overview all slides.

## Datasets

All datasets are openly available on Zenodo. See the mapping manifests in `schema/mappings/` for sources and licenses.
