# CogniStream Dashboard Testing Report

Date: 23 December 2026
Branch: aradhya-analysis

## 1. Dashboard Startup
- Command: `.\.venv\Scripts\python.exe -m streamlit run .\dashboard\app.py`
- Result: PASS
- Dashboard opened successfully on localhost:8501.

## 2. KPI Verification
Initial dashboard values:
- Total Sessions: 2,991
- Average Flow State: 60.2
- Average Cognitive Load: 33.7
- High-flow Sessions: 32.4%

Result: PASS

## 3. Filter Testing
- Task Type filter: PASS
- Developer ID filter: PASS
- KPI values updated after changing filters: PASS
- Original dashboard view restored: PASS

## 4. Chart Verification
- 3D Task Type chart: PASS
- Focus Landscape: PASS
- Hourly Heatmap: PASS
- Cognitive Load Histogram: PASS

## 5. Overall Result
All dashboard components listed above loaded successfully during
manual testing. Both filters updated the dashboard results correctly.

Note: This report records manual UI testing. It does not represent
automated testing or ClickHouse database validation.

