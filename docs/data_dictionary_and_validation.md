# CogniStream — Data Dictionary & Validation Checklist

**Assignment ID:** ITS/DA/2788  
**Organization:** Infotact Solutions  
**Team Group No 2:** Dharanish B (Team Lead), Arif Ahmed, Aradhya Kumari  
**Dataset:** `data/processed/scored_sessions.csv` (`2,991` validated work sessions)

---

## 1. Data Dictionary

| Column Name | Data Type | Range / Values | Description |
| :--- | :--- | :--- | :--- |
| `session_id` | String | Unique ID (`SES_0001`+) | Unique identifier for each developer work session |
| `developer_id` | String | `DEV_01` – `DEV_15` | Anonymized developer identifier |
| `date` | Date | `YYYY-MM-DD` | Calendar date of the recorded work session |
| `hour` | Integer | `0` – `23` | Hour of the day when the session started |
| `weekday` | String | `Monday` – `Sunday` | Day of the week derived from `date` |
| `task_type` | Category | `Feature`, `Bugfix`, `Refactor`, `CodeReview` | Primary engineering task category |
| `session_minutes` | Integer / Float | `15` – `240` | Active duration of the work session in minutes |
| `break_minutes` | Integer / Float | `>= 0` | Recovery break duration taken around/within the session |
| `ide_switches` | Integer | `>= 0` | Number of IDE/window context switches during the session |
| `interruptions` | Integer | `>= 0` | External pings, alerts, or disruptions breaking focus |
| `meetings` | Integer | `>= 0` | Number of meetings overlapping or fragmenting the session block |
| `commits` | Integer | `>= 0` | Number of Git commits produced during the session |
| `lines_changed` | Integer | `>= 0` | Net lines of code added or modified in the session |
| `build_errors` | Integer | `>= 0` | Count of build compilation/execution errors encountered |
| `test_failures` | Integer | `>= 0` | Count of automated unit/integration test failures |
| `flow_state_score` | Float | `0.0` – `100.0` | Composite deep-work quality score (`>= 70` = High Flow) |
| `cognitive_load_index` | Float | `0.0` – `100.0` | Composite mental strain score (`>= 60` = High Load) |

---

## 2. Data Cleaning & Validation Checklist

- [x] **Schema & Column Integrity:** Verified all raw telemetry features (`ide_switches`, `interruptions`, `meetings`, `break_minutes`, `build_errors`, `test_failures`, `commits`, `lines_changed`) and engineered scores exist with expected data types.
- [x] **Duplicate Removal:** Checked `session_id` uniqueness across all records; zero duplicate sessions remain (`2,991` unique sessions).
- [x] **Missing Value Handling:** Confirmed zero `NaN` or null entries across all critical telemetry and target score columns.
- [x] **Task Category Standardization:** Standardized `task_type` values strictly into `Feature`, `Bugfix`, `Refactor`, and `CodeReview`.
- [x] **Range & Outlier Bounds:**
  - `session_minutes` bounded within realistic work intervals (`15` to `240` mins).
  - Count metrics (`ide_switches`, `interruptions`, `meetings`, `commits`, `lines_changed`, `build_errors`, `test_failures`, `break_minutes`) verified non-negative (`>= 0`).
  - `flow_state_score` and `cognitive_load_index` normalized strictly within `[0, 100]`.
- [x] **Distribution Sanity Check:** Confirmed `32.4%` High-Flow sessions (`>= 70`) and `11.2%` High-Load bottleneck sessions (`>= 60`) align with expected engineering telemetry patterns.
- [x] **End-to-End Pipeline Reproducibility:** Verified `src/generate_data.py` -> `notebooks/01_cleaning.ipynb` -> `notebooks/02_eda.ipynb` -> `notebooks/03_scoring.ipynb` -> `data/processed/scored_sessions.csv` executes cleanly without errors.
