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

# CogniStream — Week 1 Integration & Analysis Review Notes

**Date:** 2026-12-18  
**Reviewer:** Dharanish B (Team Lead)  
**Branch Reviewed:** `aradhya-analysis` (`methodology_and_findings.md`, `kmeans_clustering_analysis.md`)

---

## 1. Review Summary
- **Segment & High-Load Analysis:** Validated `2,991` sessions with `334` High-Load sessions (`11.17%`, `cognitive_load_index >= 60`). Strongest correlations with Cognitive Load are `interruptions` (`0.861`), `ide_switches` (`0.855`), and `meeting_minutes` (`0.710`).
- **K-Means Clustering (3 Clusters):** Clean separation converged in `29` iterations:
  - Cluster 1: `433` sessions (Avg Flow `31.08`, Avg Load `69.62`)
  - Cluster 2: `1,163` sessions (Avg Flow `55.24`, Avg Load `38.69`)
  - Cluster 3: `1,395` sessions (Avg Flow `73.47`, Avg Load `18.34`)

## 2. Schema & Formatting Alignment Items
- Clean up literal `\n` characters in Section 7's markdown table inside `methodology_and_findings.md`.
- Align developer ID documentation (`DEV_01`–`DEV_15` vs. `30` numeric developer IDs) and column naming (`meetings` vs. `meeting_minutes`) with `docs/data_dictionary_and_validation.md`.
- Confirm scoring formulas and feature weights for `flow_state_score` and `cognitive_load_index` before publishing final root-cause claims.

## 3. Next Integration Steps
- Pending pipeline status check-in from Arif.
- Sync local `main` branch and integrate `clustered_sessions.csv` into the Streamlit dashboard.

## Windows Setup & Dashboard Guide

### Prerequisites
- Windows 10 or later
- Python 3.12
- Git

### Installation
1. Clone the repository:
   `git clone https://github.com/Dharanish1410/CogniStream.git`
2. Open the project directory:
   `cd CogniStream`
3. Create a virtual environment:
   `py -3.12 -m venv .venv`
4. Activate the environment:
   `.\.venv\Scripts\Activate.ps1`
5. Install dependencies:
   `python -m pip install -r requirements.txt`

### Run the Dashboard
Execute:
`python -m streamlit run dashboard/app.py`

Open `http://localhost:8501` in your browser.

### Troubleshooting
- Activate `.venv` before launching the dashboard.
- Install dependencies if any required package is missing.
- Confirm that `data/processed/scored_sessions.csv` exists.

## CogniStream Architecture

The project uses the following components to process developer activity events:

- **Event Generation:** Python generates synthetic coding, Slack, CI alert, and GitHub commit events.
- **Orchestration:** Apache Airflow schedules the daily extraction and loading tasks.
- **Data Storage:** ClickHouse stores the generated events in the `events` table.
- **Data Processing:** Polars processes coding events into flow blocks. A flow block is classified as a flow block when its duration is at least 90 minutes.
- **Backend:** FastAPI provides endpoints for summary, developer, team, and interruption data.
- **Frontend:** React displays team-level KPIs, date and team filters, and 3D-style charts.

### Data Flow

`Python Event Generator → Airflow → ClickHouse → Polars → FastAPI → React Dashboard`

The React dashboard uses the `/teams` and `/interruptions` API endpoints to display team-level flow and context-switching information.
