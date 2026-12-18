# Problem Statement: CogniStream — Developer Flow-State & Cognitive Load Analytics

**Assignment ID:** ITS/DA/2788
**Organization:** Infotact Solutions
**Team Group No 2:** Dharanish B (Team Lead), Arif Ahmed, Aradhya Kumari

---

## 1. Background & Problem Context
Software engineering teams frequently lose deep-work productivity due to fragmented schedules, excessive context switching, recurring build/test failures, and meeting overload. Traditional productivity metrics (such as raw commit count or lines of code) fail to capture **developer cognitive strain** or **sustained flow states**, often leading to hidden burnout and delivery bottlenecks.

## 2. Project Objective
**CogniStream** aims to build an end-to-end data analytics pipeline and interactive BI dashboard that ingests developer session telemetry, quantifies **Flow-State Score (0–100)** and **Cognitive Load Index (0–100)**, and uncovers actionable workflow patterns to improve developer focus and team efficiency.

## 3. Key Analytical Questions
1. Which session factors (IDE switches, interruptions, meetings, break intervals) most strongly degrade a developer's Flow-State Score?
2. How do build errors and test failures correlate with high Cognitive Load across different task types (`Feature`, `Bugfix`, `Refactor`, `CodeReview`)?
3. What are the peak deep-work time windows during the day/week for engineering teams?
4. Which workflow interventions (e.g., meeting-free blocks, structured breaks) yield the highest flow recovery?

## 4. Core Metrics & Scoring Framework
* **Flow-State Score (0–100):** Measures uninterrupted deep-work quality based on active session duration, code output (`commits`, `lines_changed`), and low fragmentation (`ide_switches`, `interruptions`).
* **Cognitive Load Index (0–100):** Measures mental strain driven by error friction (`build_errors`, `test_failures`), context switching, meeting density, and insufficient recovery breaks (`break_minutes`).

## 5. Planned Deliverables
* **Data Layer (`data/`, `src/`):** Clean, validated developer telemetry dataset + automated scoring pipeline.
* **Exploratory Analysis (`notebooks/`):** Statistical summary, correlation matrix, and 5–6 data-backed insights.
* **Interactive Dashboard (`dashboard/`):** Executive & team-level views of Flow vs. Cognitive Load trends.
* **Documentation & Presentation (`docs/`, `reports/`):** Data dictionary, weekly write-ups, final analytical report, and demo deck.