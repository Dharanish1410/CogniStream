# CogniStream â€” Week 2 Review Notes



## 1. Week 2 Milestones



- Reviewed the event data validation process.

- Generated and validated a sample event JSON file.

- Reviewed the flow-block detection logic.

- Reviewed the ClickHouse loading process.

- Reviewed the FastAPI endpoints.

- Documented pending database-level validation.



## 2. Project Pipeline Overview



CogniStream processes developer activity events and calculates focus and flow-session metrics.



### Pipeline Flow



```text

Mock Data Generator

&#x20;       |

&#x20;       v

JSON Event Data

&#x20;       |

&#x20;       v

Data Cleaning and Validation

&#x20;       |

&#x20;       v

ClickHouse Events Table

&#x20;       |

&#x20;       v

Flow Block Transformation

&#x20;       |

&#x20;       v

FastAPI Endpoints

&#x20;       |

&#x20;       v

Dashboard and Analytics

```



## 3. Flow Block Logic



The `transform/flow.py` module identifies coding sessions.



- Events are sorted by developer ID and timestamp.

- Coding events are selected for flow-block calculation.

- A time gap greater than 5 minutes starts a new block.

- Slack messages and CI alerts split flow blocks.

- A block qualifies as a flow block when its duration is at least 90 minutes.

- Exactly 90 minutes qualifies as a flow block.

- Exactly 5 minutes between coding events does not start a new block.



Note: Simplified flow-logic tests passed. Direct testing of the actual Polars implementation is pending.



## 4. FastAPI Endpoints



The API provides three main endpoints:



### GET /health



Checks whether the API application is responding.



Expected response:



```json

{"status": "ok"}

```



Note: This endpoint does not independently verify ClickHouse connectivity.



### GET /summary



Provides daily summary information:



- Total flow blocks

- Number of qualifying flow blocks

- Total flow minutes



### GET /developers



Provides developer-level information:



- Developer ID

- Team

- Total blocks

- Flow blocks

- Flow minutes



## 5. Sample Data Validation



The generated sample file `data/2026-12-22.json` was validated.



| Validation | Result |

|---|---:|

| Total events | 1,819 |

| Null/empty required fields | 0 |

| Duplicate event IDs | 0 |

| Invalid timestamps | 0 |



Event distribution:



| Event Type | Count |

|---|---:|

| Coding | 1,763 |

| Commit | 35 |

| CI Alert | 12 |

| Slack Message | 9 |



All five simplified flow-logic test cases passed.



## 6. ClickHouse Validation Status



ClickHouse database-level validation is pending because a ClickHouse service was not available in the local Docker environment.



The following checks still need to be performed against the actual database:



- Null values in required columns.

- Duplicate event IDs.

- Timestamp validity and UTC consistency.

- Actual event counts.

- Flow-block results using the real Polars implementation.



The local JSON validation results should not be treated as database validation results.



## 7. Code Review Observations



- The flow transformation uses a 90-minute threshold.

- The event loader removes null rows and duplicate event IDs before insertion.

- The ClickHouse table uses `ReplacingMergeTree`.

- The API uses environment variables for ClickHouse connection settings.

- The API date parameter should receive validation before


