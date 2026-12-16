# CogniStream: Developer Flow-State & Cognitive Load Analytics

**Internship Assignment:** ITS/DA/2788 (Infotact Solutions)  
**Team Group No 2:** Dharanish B (Team Lead), Arif Ahmed, Aradhya Kumari  

## Overview
CogniStream analyzes developer work session telemetry to compute **Flow-State Score (0–100)** and **Cognitive Load Index (0–100)** across task types (`Feature`, `Bugfix`, `Refactor`, `CodeReview`) so teams can spot focus bottlenecks, context switching, and high-load sessions.

## Project Structure
- `data/` — Raw (`raw_telemetry.csv`) and processed (`clean.csv`, `scored_sessions.csv`) telemetry datasets
- `notebooks/` — Data cleaning (`01_cleaning.ipynb`), Exploratory Data Analysis (`02_eda.ipynb`), and scoring (`03_scoring.ipynb`) notebooks
- `src/` — Data generation (`generate_data.py`), validation, and scoring scripts
- `dashboard/` — Interactive BI dashboard files and visual assets
- `docs/` — Problem statement, data dictionary, and methodology docs
- `reports/` — Weekly updates, final report, and presentation slides

## Pipeline & Progress
- **Data Generation (`src/generate_data.py`):** Generates synthetic developer session telemetry (`3,011` initial rows, `14` columns).
- **Cleaning (`notebooks/01_cleaning.ipynb`):** Drops duplicate rows, replaces non-positive `session_minutes` with valid median duration, imputes missing `lines_changed` using `task_type` medians, and saves `data/processed/clean.csv` (`2,991` rows).
- **EDA (`notebooks/02_eda.ipynb`):** Analyzes `task_type` distributions, session durations, errors, and correlations (such as `interruptions` vs. `ide_switches`).
- **Scoring (`notebooks/03_scoring.ipynb`):** Computes `flow_state_score` (0–100) and `cognitive_load_index` (0–100) and saves `data/processed/scored_sessions.csv` (`2,991` rows, `16` columns).
