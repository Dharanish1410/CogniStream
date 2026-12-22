# CogniStream â€” Data Dictionary & Validation Checklist

**Assignment ID:** ITS/DA/2788
**Organization:** Infotact Solutions
**Team Group No. 2:** Dharanish B (Team Lead), Arif Ahmed, Aradhya Kumari
**Dataset:** `data/processed/scored_sessions.csv`
**Total Records:** 2,991 validated work sessions
**Total Columns:** 16

---

## 1. Data Dictionary

The following data dictionary describes the actual columns available in the processed scored-session dataset.

| Column Name | Data Type | Range / Values | Description |
|---|---|---|---|
| `session_id` | Identifier | Unique session identifiers | Unique identifier assigned to each developer work session |
| `developer_id` | Identifier | Numeric IDs: 1â€“30 | Anonymized developer identifier |
| `date` | Date | YYYY-MM-DD | Calendar date of the recorded work session |
| `start_time` | Time | HH:MM | Time at which the work session started |
| `task_type` | Category | Feature, Bugfix, Refactor, CodeReview | Primary engineering task category |
| `session_minutes` | Float | Numeric duration in minutes | Total duration of the recorded work session |
| `commits` | Integer | >= 0 | Number of Git commits produced during the session |
| `lines_changed` | Integer | >= 0 | Number of code lines changed during the session |
| `ide_switches` | Integer | >= 0 | Number of IDE or application context switches |
| `interruptions` | Integer | >= 0 | Number of external interruptions during the session |
| `meeting_minutes` | Numeric | >= 0 | Total meeting time associated with the session, measured in minutes |
| `break_minutes` | Float | >= 0 | Duration of breaks associated with the session |
| `build_errors` | Integer | >= 0 | Number of build or compilation errors encountered |
| `test_failures` | Integer | >= 0 | Number of automated test failures |
| `flow_state_score` | Float | 2.9â€“100.0 observed | Composite Flow State Score, calculated on a 0â€“100 scale |
| `cognitive_load_index` | Float | 0.0â€“100.0 observed | Composite Cognitive Load Index, calculated on a 0â€“100 scale |

**Schema notes:**

- The processed dataset contains 16 columns.
- `session_id` values do not use the `SES_0001` naming format described in the earlier draft.
- `developer_id` contains 30 numeric developer identifiers rather than `DEV_01` to `DEV_15`.
- The dataset includes `start_time`; separate `hour` and `weekday` columns are not present.
- The correct meeting-related field is `meeting_minutes`, not `meetings`.
- `meeting_minutes` represents meeting duration in minutes, not the number of meetings.
- Both calculated scores are stored on a 0â€“100 scale.

---

## 2. Data Cleaning & Validation Checklist

The following checks were performed on the processed dataset.

### A. Schema & Column Integrity

- [x] Verified the processed dataset contains 16 columns.
- [x] Verified the presence of all expected session and developer identifiers.
- [x] Confirmed the correct column names, including `start_time` and `meeting_minutes`.
- [x] Verified that `flow_state_score` and `cognitive_load_index` are available.
- [x] Confirmed that the dataset contains 30 unique developer IDs.

### B. Duplicate Removal

- [x] Checked the dataset for exact duplicate rows.
- [x] Confirmed zero exact duplicate rows.
- [x] Checked session records for duplicate identifiers.
- [x] Confirmed 2,991 session records.

### C. Missing Value Handling

- [x] Checked the dataset for missing values.
- [x] Confirmed zero missing values across the processed dataset.
- [x] Verified that the score columns contain no missing entries.

### D. Task Category Standardization

- [x] Verified the available task categories.
- [x] Confirmed the four task types:
  - Feature
  - Bugfix
  - Refactor
  - CodeReview
- [x] Used consistent task categories for task-wise analysis.

### E. Range & Outlier Validation

- [x] Checked session duration values for valid numeric representation.
- [x] Checked count-based telemetry fields for non-negative values.
- [x] Verified that `meeting_minutes` represents numeric meeting duration.
- [x] Verified that `flow_state_score` remains within the 0â€“100 range.
- [x] Verified that `cognitive_load_index` remains within the 0â€“100 range.
- [x] Reviewed score distributions and segment classifications.

### F. Score Validation

- [x] Verified the Flow State Score calculation in `notebooks/03_scoring.ipynb`.
- [x] Verified the Cognitive Load Index calculation in `notebooks/03_scoring.ipynb`.
- [x] Checked that the Flow State Score component weights total 100%.
- [x] Checked that the Cognitive Load Index component weights total 100%.
- [x] Confirmed final score rounding to one decimal place.
- [x] Confirmed final score clipping to the 0â€“100 range.
- [x] Used `flow_state_score >= 70` as the High-Flow classification threshold.
- [x] Used `cognitive_load_index >= 60` as the High-Load classification threshold.

### G. Distribution Sanity Check

- [x] Verified the total number of scored sessions: 2,991.
- [x] Verified the High-Load session count: 334.
- [x] Confirmed the High-Load rate: 11.17%.
- [x] Reviewed Flow State and Cognitive Load distributions.
- [x] Compared High-Load and Not High-Load session patterns.

### H. Pipeline and Reproducibility

The project uses the following documented processing workflow:

1. Raw telemetry data generation.
2. Data cleaning and validation through `notebooks/01_cleaning.ipynb`.
3. Exploratory Data Analysis through `notebooks/02_eda.ipynb`.
4. Flow State and Cognitive Load calculation through `notebooks/03_scoring.ipynb`.
5. Export of the processed dataset to `data/processed/scored_sessions.csv`.

- [x] Verified the scoring notebook and its calculation logic.
- [x] Confirmed that the processed scored-session CSV is available.
- [x] Confirmed that the final dataset contains both calculated score columns.

---

## 3. Validation Summary

| Validation Check | Result |
|---|---|
| Total Records | 2,991 |
| Total Columns | 16 |
| Unique Developers | 30 |
| Missing Values | 0 |
| Exact Duplicate Rows | 0 |
| Task Categories | 4 |
| High-Load Sessions | 334 |
| High-Load Rate | 11.17% |
| Flow Score Range | 0â€“100 |
| Cognitive Load Range | 0â€“100 |

---

## 4. Conclusion

The processed CogniStream dataset contains 2,991 developer work sessions with 16 validated columns.

The data dictionary has been aligned with the actual processed CSV schema. The validation process covers column integrity, missing values, duplicate records, task categories, numeric ranges, score calculations, and dataset consistency.

The validated dataset provides the foundation for Exploratory Data Analysis, task-wise comparisons, developer session analysis, clustering, and interactive dashboard development.

The scoring formulas are maintained in `notebooks/03_scoring.ipynb`, while the calculated results are available in `data/processed/scored_sessions.csv`.

These validation steps help maintain consistency and reliability throughout the CogniStream analytics workflow.

---

## 5. Week 2 — Event Pipeline Validation

### A. Local Sample Event Validation

A generated sample JSON file (`data/2026-12-22.json`) was checked using a Python standard-library validation script.

| Validation Check | Result |
|---|---:|
| Total Events | 1,819 |
| Rows with Null/Empty Required Fields | 0 |
| Duplicate Event IDs | 0 |
| Invalid Timestamps | 0 |

**Event Type Distribution:**

| Event Type | Count |
|---|---:|
| Coding | 1,763 |
| Commit | 35 |
| CI Alert | 12 |
| Slack Message | 9 |
| Total | 1,819 |

### B. Flow Block Logic — Preliminary Edge-Case Checks

A simplified Python test implementation was used to check the expected flow-block boundary conditions.

| Test Case | Result |
|---|---|
| Exactly 90-minute duration | PASS |
| 89-minute duration | PASS |
| Exactly 5-minute gap | PASS |
| More than 5-minute gap | PASS |
| Interruption splits a block | PASS |

All five simplified logic tests passed.

**Validation limitation:** These tests do not execute the actual Polars implementation in `transform/flow.py`. Direct implementation testing remains pending.

### C. ClickHouse Validation Status

The ClickHouse `events` table could not be inspected because a ClickHouse service was not available in the checked local Docker containers.

The following database-level checks remain pending:

- Null values in stored event records.
- Duplicate event IDs in ClickHouse.
- Stored timestamp format and UTC consistency.
- Actual flow-block results against database records.

The local JSON validation results must not be interpreted as completed ClickHouse database validation.

### D. Review Notes

- The sample generator produced 1,819 events across four event types.
- Required fields were present in all generated sample records.
- No duplicate event IDs or invalid timestamps were detected in the sample.
- The simplified flow logic passed all five expected boundary checks.
- Further validation is required against the actual Polars implementation and ClickHouse data.

