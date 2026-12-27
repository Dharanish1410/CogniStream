# CogniStream: Developer Flow-State & Cognitive Load Analytics

**Internship Assignment:** ITS/DA/2788 (Infotact Solutions)
**Team Group No 2:** Dharanish B (Team Lead), Arif Ahmed, Aradhya Kumari

## Problem Statement
Engineering productivity is often measured using flawed metrics like "lines of code written" or "tickets closed." These measure output but ignore the friction of the development process, failing to identify what actually blocks deep, focused work.

## Architecture
Mock events → Airflow → Polars → ClickHouse → FastAPI → React + Tremor

## Project Structure
- `extract/`: mock event generation
- `transform/`: loading and flow-block logic
- `dags/`: Airflow DAG
- `api/`: FastAPI backend
- `web/`: React team dashboard
- `notebooks/`, `src/`: session cleaning, EDA, scoring, clustering
- `dashboard/`: earlier Streamlit prototype
- `docs/`: documentation and review notes

## Quick Start (PowerShell)
```powershell
docker start ch airflow_cogni
pip install fastapi uvicorn polars pyarrow clickhouse-connect
uvicorn api.main:app --reload
```
In a second terminal:
```powershell
cd web
npm install --legacy-peer-deps
npm run dev
```
Airflow: http://localhost:8080 (DAG `cognistream`). Dashboard: http://localhost:5173.
The `docker start` command assumes the containers already exist.

## API Endpoints
- `GET /health`
- `GET /teams?day=YYYY-MM-DD`
- `GET /interruptions?day=YYYY-MM-DD`

## Methodology
- **Data:** synthetic coding, commit, Slack and CI alert events.
- **Flow block:** 90+ minutes of coding. A gap over 5 minutes, a Slack message or a CI alert ends the block.
- **Context-switch cost:** estimated, assumed 15 minutes per Slack message or CI alert. This is not a measured value.
- **Reporting:** team level only. Individual rankings are omitted.

## Session Analysis (separate synthetic dataset)
2,991 cleaned sessions, grouped by K-Means into 3 exploratory clusters:

| Cluster | Sessions | Avg Flow | Avg Load |
|---|---|---|---|
| 1 | 433 | 31.08 | 69.62 |
| 2 | 1,163 | 55.24 | 38.69 |
| 3 | 1,395 | 73.47 | 18.34 |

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
## Limitations
All data is synthetic. Results are exploratory and are not judgments of individual ability or mental health.
