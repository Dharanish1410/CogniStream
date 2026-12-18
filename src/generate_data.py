import numpy as np, pandas as pd
from pathlib import Path

rng = np.random.default_rng(42)
N_DEV, DAYS = 30, 30
start = pd.Timestamp("2026-11-02")
TASKS = ["Feature", "Bugfix", "Refactor", "CodeReview"]
TASK_P = [0.4, 0.25, 0.2, 0.15]
ERR_RATE = {"Feature": 1.0, "Bugfix": 1.8, "Refactor": 1.2, "CodeReview": 0.4}

rows, sid = [], 0
for dev in range(1, N_DEV + 1):
    focus = rng.normal(1.0, 0.15)
    for d in range(DAYS):
        day = start + pd.Timedelta(days=d)
        if day.dayofweek >= 5:
            continue
        for _ in range(rng.integers(3, 7)):
            sid += 1
            hour, minute = int(rng.integers(9, 19)), int(rng.integers(0, 60))
            task = rng.choice(TASKS, p=TASK_P)
            meeting_hour = hour in (10, 11, 15)
            meeting_min = int(rng.choice([0, 15, 30, 60],
                              p=[.4, .2, .25, .15] if meeting_hour else [.8, .1, .07, .03]))
            interruptions = int(rng.poisson(1 + meeting_min / 20 + (0.8 if meeting_hour else 0)))
            ide_sw = int(rng.poisson(5 + interruptions * 3 + (4 if task == "Refactor" else 0)))
            session_min = float(np.clip(rng.normal(70, 20) * focus
- interruptions * 6 - meeting_min * 0.3, 10, 180))
            late = hour >= 17
            build_err = int(rng.poisson(ERR_RATE[task] * (1 + ide_sw * 0.1) * (1.3 if late else 1)))
            test_fail = int(rng.poisson(ERR_RATE[task] * (0.5 + build_err * 0.3)))
            break_min = float(np.clip(rng.normal(10, 6) - (session_min - 60) * 0.05, 0, 30))
            commits = int(rng.poisson(max(0.2, 1.4 * session_min / 60 * (0.3 if task == "CodeReview" else 1))))
            lines = int(max(0, rng.normal(40 * commits + 10, 20)))
            rows.append({
                "session_id": sid, "developer_id": dev, "date": day.date(),
                "start_time": f"{hour:02d}:{minute:02d}", "task_type": task,
                "session_minutes": round(session_min, 1), "commits": commits,
                "lines_changed": lines, "ide_switches": ide_sw,
                "interruptions": interruptions, "meeting_minutes": meeting_min,
                "break_minutes": round(break_min, 1),
                "build_errors": build_err, "test_failures": test_fail,
            })

df = pd.DataFrame(rows)
df.loc[rng.choice(df.index, int(0.02 * len(df)), replace=False), "lines_changed"] = np.nan
df = pd.concat([df, df.sample(20, random_state=1)], ignore_index=True)
df.loc[rng.choice(df.index, 5, replace=False), "session_minutes"] = -10

Path("data/raw").mkdir(parents=True, exist_ok=True)
df.to_csv("data/raw/raw_telemetry.csv", index=False)
print(df.shape)
print(df.head())