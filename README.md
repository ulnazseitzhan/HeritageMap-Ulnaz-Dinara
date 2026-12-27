# HeritageMap

Interactive map and route planner for heritage sites of Akmola Region, Kazakhstan.
Capstone Project 2026, group SE-2408: Ulnaz Seitzhan, Nurbauly Dinara.

Current state: proof of concept of route planning (no web interface yet).

## Run

Python 3.10 or newer. The planner itself needs no extra packages.

    pip install -r requirements.txt
    python -m pytest
    python -m heritagemap --district Korgalzhyn --start niyaz-bi
    python -m scripts.benchmark

Filters: `--theme` (mausoleum, history, nature-legend, archaeology), `--district`, `--start` (site id).

## Structure

- `heritagemap/geo.py` distance between coordinates
- `heritagemap/catalog.py` loading, validation, filters, nearby search
- `heritagemap/routing.py` nearest neighbour, 2-opt, exact reference method
- `data/sites.json` 24 sites with source links; `verified` shows whether the source page was checked
- `docs/` requirements, architecture, plan, risks, AI log

## Limits

Distances are straight lines. Road length (x 1.3), speed (60 km/h) and visit time (45 min) are assumptions.
AI use is described in `docs/ai-log.md`.
