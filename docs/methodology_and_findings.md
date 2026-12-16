# CogniStream — Scoring Methodology & Segment Findings

**Owner:** Aradhya Thakur  
**Analysis input:** `data/processed/scored_sessions.csv`  
**Dataset period:** 2026-11-02 to 2026-12-01  
**Rows / columns:** 2,991 sessions / 17 columns

## 1. Purpose
This document records developer-wise and task-type score patterns and the profile of High-Load sessions using the supplied scored-session dataset.

## 2. Dataset and data-quality checks
- Total sessions: **2,991**
- Unique developers: **30**
- Task types: **Bugfix, CodeReview, Feature, Refactor**
- Missing values: **0**
- Duplicate rows: **0**
- Date range: **2026-11-02 to 2026-12-01**

The supplied CSV has no missing values or exact duplicate rows.

## 3. Scoring methodology — confirmation required

The dataset already contains two computed fields: `flow_state_score` and `cognitive_load_index`.

**The CSV does not include the underlying formulas, feature weights, normalization procedure, score clipping rules, or missing-value handling used to calculate these fields.** This analysis therefore does not invent an official scoring formula.

**Action for project owner:** Confirm the exact Flow State Score and Cognitive Load Index formulas, including feature weights, direction, normalization, missing-value handling, and score range. Add the confirmed formulas here before treating this section as the official scoring methodology.

### Analysis rule used
A session is labelled **High-Load** when `cognitive_load_index >= 60`. This threshold comes from the project instruction.

## 4. Overall summary
- Mean Flow State Score: **60.24**
- Mean Cognitive Load Index: **33.67**
- High-Load sessions: **334 / 2,991 (11.17%)**

## 5. Task-type breakdown

| Task type | Sessions | Mean Flow State | Mean Cognitive Load | High-Load sessions | High-Load rate |
|---|---:|---:|---:|---:|---:|
| Bugfix | 769 | 61.52 | 38.41 | 114 | 14.82% |
| Refactor | 578 | 58.76 | 38.74 | 77 | 13.32% |
| Feature | 1192 | 60.97 | 31.68 | 119 | 9.98% |
| CodeReview | 452 | 58.03 | 24.40 | 24 | 5.31% |

Bugfix has the highest High-Load rate (**14.82%**), followed by Refactor (**13.32%**). CodeReview has the lowest rate (**5.31%**). These are descriptive comparisons, not proof that task type causes cognitive load.

## 6. Developer-wise breakdown
- Highest mean Flow State: developer **24** (68.88).
- Highest mean Cognitive Load: developer **28** (39.27).
- Highest High-Load session rate: developer **28** (19.19%, 19 of 99 sessions).

The CSV contains numeric developer IDs only, not names. Interpret individual comparisons cautiously because session counts and context differ.

## 7. High-Load profile and candidate indicators

There are **334 High-Load sessions (11.17%)**.

| Variable | Not High-Load | High-Load |
|---|---:|---:|
| session_minutes | 57.96 | 28.53 |\n| commits | 1.23 | 0.71 |\n| lines_changed | 59.55 | 39.25 |\n| ide_switches | 9.69 | 22.27 |\n| interruptions | 1.35 | 5.02 |\n| meeting_minutes | 6.39 | 40.60 |\n| break_minutes | 10.47 | 11.47 |\n| build_errors | 2.31 | 4.57 |\n| test_failures | 1.43 | 2.86 |\n| flow_state_score | 63.87 | 31.40 |\n| cognitive_load_index | 28.52 | 74.69 |\n
### Correlation with Cognitive Load

| Variable | Pearson correlation |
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

The strongest positive associations are interruptions (**0.861**), IDE switches (**0.855**), and meeting minutes (**0.710**). Flow State Score has a negative association (**-0.748**). Correlation does not establish causality. Verify whether these variables are direct inputs to the Cognitive Load formula, because that could create built-in relationships.

## 8. Key findings
1. **11.17%** of sessions meet the High-Load rule.
2. Bugfix and Refactor have the highest High-Load rates among the four task types.
3. Interruptions, IDE switches, and meeting minutes have the strongest positive correlations with Cognitive Load among recorded variables.
4. High-Load sessions have higher average interruptions, IDE switches, meeting minutes, build errors, and test failures than other sessions.
5. Developer 28 has the highest average High-Load rate in this dataset; this is a signal for contextual review, not a judgement about an individual.

## 9. Recommendations for follow-up
- Review interruption patterns and meeting load around High-Load sessions.
- Compare Bugfix and Refactor sessions by error counts and interruption levels.
- Check whether high IDE switching reflects tool friction, task complexity, or normal workflow.
- Confirm score formulas before publishing root-cause claims or recommendations.

## 10. Limitations
- Observational session data cannot prove cause and effect.
- Numeric developer IDs do not provide names or role context.
- Score formulas and feature weights are not present in this CSV.
- Correlations may partly reflect the score-construction formula.
- Findings describe this dataset period only (2026-11-02 to 2026-12-01).

## 11. Analysis Review and Validation Notes

- The High-Load threshold used for this analysis is a Cognitive Load Index of 60 or above.
- Segment comparisons should consider both session counts and High-Load percentages.
- Developer-level results should be interpreted carefully and should not be used to judge individual performance.
- Correlation results indicate associations, not confirmed causal relationships.
- Further validation is recommended before making workflow or productivity recommendations.
- The analysis should be reviewed again when new scored session data becomes available.
