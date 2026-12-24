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

## Limitations
All data is synthetic. Results are exploratory and are not judgments of individual ability or mental health.