# CogniStream â€” Scoring Methodology & Segment Findings

**Owner:** Aradhya kumari
**Analysis input:** `data/processed/scored_sessions.csv`
**Scoring source:** `notebooks/03_scoring.ipynb`
**Dataset period:** 2026-11-02 to 2026-12-01
**Rows / columns:** 2,991 sessions / 16 columns

## 1. Purpose

This document presents the scoring methodology, developer-wise and task-type analysis, High-Load session patterns, and key findings from the CogniStream developer analytics dataset.

The analysis focuses on understanding Flow State Score and Cognitive Load Index patterns across different development activities.

## 2. Dataset and Data Quality Checks

- Total sessions: **2,991**
- Unique developers: **30**
- Task types: **Bugfix, CodeReview, Feature, Refactor**
- Missing values: **0**
- Duplicate rows: **0**
- Date range: **2026-11-02 to 2026-12-01**
- Total columns: **16**

The supplied CSV contains no missing values or exact duplicate rows.

## 3. Scoring Methodology

The scoring formulas were verified from `notebooks/03_scoring.ipynb`.

Both scores are calculated using normalized components and weighted combinations.

### A. Flow State Score

Flow State Score represents session focus, reduced IDE switching, fewer interruptions, and steady development output.

**Formula:**

Flow State Score = 100 Ã— (
0.35 Ã— Focus Duration
+ 0.25 Ã— Low Switching
+ 0.25 Ã— Low Interruptions
+ 0.15 Ã— Steady Output
)

**Component calculations:**

| Component | Calculation | Weight |
|---|---|---:|
| Focus Duration | clip(session_minutes / 120, 0, 1) | 35% |
| Low Switching | 1 - clip(ide_switches / 30, 0, 1) | 25% |
| Low Interruptions | 1 - clip(interruptions / 8, 0, 1) | 25% |
| Steady Output | clip(commits Ã— 0.5 + lines_changed / 150, 0, 1) | 15% |

### B. Cognitive Load Index

Cognitive Load Index estimates session load based on IDE switching, interruptions, meeting time, and development errors.

**Formula:**

Cognitive Load Index = 100 Ã— (
0.30 Ã— Switch Load
+ 0.25 Ã— Interrupt Load
+ 0.20 Ã— Meeting Load
+ 0.25 Ã— Error Load
)

**Component calculations:**

| Component | Calculation | Weight |
|---|---|---:|
| Switch Load | clip(ide_switches / 25, 0, 1) | 30% |
| Interrupt Load | clip(interruptions / 6, 0, 1) | 25% |
| Meeting Load | clip(meeting_minutes / 60, 0, 1) | 20% |
| Error Load | clip((build_errors + test_failures) / 10, 0, 1) | 25% |

### C. Normalization and Score Handling

- `clip(x, 0, 1)` restricts component values to the range 0â€“1.
- Both weighted scores are multiplied by 100.
- Final scores are rounded to one decimal place.
- Final scores are clipped to the range 0â€“100.
- The scoring calculations are implemented in `notebooks/03_scoring.ipynb`.
- The calculated scores are stored in `data/processed/scored_sessions.csv`.

### D. Analysis Thresholds

- **High-Flow:** `flow_state_score >= 70`
- **High-Load:** `cognitive_load_index >= 60`

These thresholds are used to classify sessions for the segment analysis.

## 4. Overall Summary

- Mean Flow State Score: **60.24**
- Mean Cognitive Load Index: **33.67**
- High-Load sessions: **334 / 2,991 (11.17%)**

The results show that most sessions do not fall into the High-Load category under the selected threshold.

## 5. Task-Type Breakdown

| Task Type | Sessions | Mean Flow State | Mean Cognitive Load | High-Load Sessions | High-Load Rate |
|---|---:|---:|---:|---:|---:|
| Bugfix | 769 | 61.52 | 38.41 | 114 | 14.82% |
| Refactor | 578 | 58.76 | 38.74 | 77 | 13.32% |
| Feature | 1192 | 60.97 | 31.68 | 119 | 9.98% |
| CodeReview | 452 | 58.03 | 24.40 | 24 | 5.31% |

**Key observations:**

- Bugfix has the highest High-Load rate at **14.82%**.
- Refactor follows with a High-Load rate of **13.32%**.
- Feature sessions have a High-Load rate of **9.98%**.
- CodeReview has the lowest High-Load rate at **5.31%**.

These are descriptive comparisons and do not establish that task type directly causes cognitive load.

## 6. Developer-Wise Breakdown

The developer-wise analysis identified the following results:

- Highest mean Flow State Score: Developer **24** with **68.88**.
- Highest mean Cognitive Load Index: Developer **28** with **39.27**.
- Highest High-Load session rate: Developer **28** with **19.19% (19 of 99 sessions)**.

The dataset contains numeric developer IDs rather than personal names.

Developer-level comparisons should be interpreted cautiously because session counts, task types, and working contexts may differ.

These findings should not be treated as individual performance rankings.

## 7. High-Load Profile and Candidate Indicators

There are **334 High-Load sessions (11.17%)** in the dataset.

The following table compares the average values of different variables between Not High-Load and High-Load sessions.

| Variable | Not High-Load | High-Load |
|---|---:|---:|
| session_minutes | 57.96 | 28.53 |
| commits | 1.23 | 0.71 |
| lines_changed | 59.55 | 39.25 |
| ide_switches | 9.69 | 22.27 |
| interruptions | 1.35 | 5.02 |
| meeting_minutes | 6.39 | 40.60 |
| break_minutes | 10.47 | 11.47 |
| build_errors | 2.31 | 4.57 |
| test_failures | 1.43 | 2.86 |
| flow_state_score | 63.87 | 31.40 |
| cognitive_load_index | 28.52 | 74.69 |

### Correlation with Cognitive Load

| Variable | Pearson Correlation |
|---|---:|
| interruptions | 0.861 |
| ide_switches | 0.855 |
| meeting_minutes | 0.710 |
| build_errors | 0.584 |
| test_failures | 0.441 |
| break_minutes | 0.051 |
| lines_changed | -0.147 |
| commits | -0.158 |
| session_minutes | -0.465 |
| flow_state_score | -0.748 |

**Key observations:**

- Interruptions show the strongest positive correlation with Cognitive Load (**0.861**).
- IDE switches also show a strong positive correlation (**0.855**).
- Meeting minutes have a positive correlation of **0.710**.
- Flow State Score has a negative correlation of **-0.748** with Cognitive Load.

An important consideration is that interruptions, IDE switches, and meeting minutes are direct inputs to the Cognitive Load formula. Therefore, their correlations with Cognitive Load are partly influenced by the score construction itself.

Correlation does not establish causation.

## 8. Key Findings

1. **11.17%** of all sessions meet the High-Load classification threshold.
2. Bugfix and Refactor sessions have the highest High-Load rates among the four task types.
3. Interruptions, IDE switching, and meeting minutes show the strongest positive associations with Cognitive Load.
4. High-Load sessions have higher average interruptions, IDE switches, meeting minutes, build errors, and test failures.
5. Developer 28 has the highest average High-Load rate in this dataset, but this should be treated as a signal for contextual review rather than an individual performance judgement.
6. The Flow State and Cognitive Load scores use different weighted components to represent different aspects of developer sessions.

## 9. Recommendations for Follow-Up

- Review interruption patterns and meeting load around High-Load sessions.
- Compare Bugfix and Refactor sessions using error counts and interruption levels.
- Investigate whether frequent IDE switching reflects tool friction, task complexity, or normal workflow.
- Examine the relationship between session duration, development output, and Flow State Score.
- Validate scoring behaviour and investigate workflow patterns before making root-cause claims or recommendations.
- Recheck these findings when additional session data becomes available.

## 10. Limitations

- The dataset is observational and cannot establish cause-and-effect relationships.
- Numeric developer IDs do not provide personal names or role context.
- The scoring formulas are implemented in the notebook rather than embedded in the CSV.
- Correlations may partly reflect the score-construction formula because some input variables are directly used in calculating Cognitive Load.
- The analysis covers only the dataset period from 2026-11-02 to 2026-12-01.
- Developer-level comparisons may be affected by differences in session counts and task types.
- The scoring indices are analytical indicators and should not be treated as direct clinical or psychological measurements.

## 11. Analysis Review and Validation Notes

- The scoring formulas and component weights have been verified against `notebooks/03_scoring.ipynb`.
- The High-Load threshold used in this analysis is a Cognitive Load Index of 60 or above.
- The High-Flow threshold is a Flow State Score of 70 or above.
- Segment comparisons consider both session counts and High-Load percentages.
- Developer-level results should be interpreted carefully and should not be used to judge individual performance.
- Correlation results indicate associations, not confirmed causal relationships.
- Further validation is recommended before making workflow or productivity recommendations.

**Conclusion:** The CogniStream analysis identifies meaningful patterns across developer sessions, task types, Flow State, and Cognitive Load. The results provide a foundation for further investigation into workflow interruptions, IDE switching, meeting time, and development activity.
