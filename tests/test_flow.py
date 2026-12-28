from datetime import datetime, timedelta
import polars as pl

from transform.flow import flow_blocks


def test_slack_and_ci_alert_break_flow_blocks():
    t0 = datetime(2026, 12, 22, 10, 0, 0)
    rows = [
        {"dev_id": "d1", "team": "Team A", "event_type": "coding", "ts": t0 + timedelta(minutes=m)}
        for m in range(0, 61, 5)
    ]
    rows.append({"dev_id": "d1", "team": "Team A", "event_type": "slack_message", "ts": t0 + timedelta(minutes=63)})
    rows.extend(
        {"dev_id": "d1", "team": "Team A", "event_type": "coding", "ts": t0 + timedelta(minutes=m)}
        for m in range(65, 166, 5)
    )
    rows.append({"dev_id": "d1", "team": "Team A", "event_type": "ci_alert", "ts": t0 + timedelta(minutes=168)})
    rows.extend(
        {"dev_id": "d1", "team": "Team A", "event_type": "coding", "ts": t0 + timedelta(minutes=m)}
        for m in range(170, 201, 5)
    )

    out = flow_blocks(pl.DataFrame(rows)).sort("block_id")
    assert out.height == 3
    assert out["minutes"].to_list() == [60.0, 100.0, 30.0]
    assert out["is_flow"].to_list() == [False, True, False]


def test_gap_over_five_minutes_breaks_flow_block():
    t0 = datetime(2026, 12, 22, 11, 0, 0)
    rows = [
        {"dev_id": "d2", "team": "Team B", "event_type": "coding", "ts": t0},
        {"dev_id": "d2", "team": "Team B", "event_type": "coding", "ts": t0 + timedelta(minutes=4)},
        {"dev_id": "d2", "team": "Team B", "event_type": "coding", "ts": t0 + timedelta(minutes=12)},
    ]
    rows.extend(
        {"dev_id": "d2", "team": "Team B", "event_type": "coding", "ts": t0 + timedelta(minutes=m)}
        for m in range(17, 113, 5)
    )

    out = flow_blocks(pl.DataFrame(rows)).sort("block_id")
    assert out.height == 2
    assert out["minutes"].to_list() == [4.0, 100.0]
    assert out["is_flow"].to_list() == [False, True]


def test_empty_dataframe_returns_no_blocks():
    empty = pl.DataFrame(
        schema={
            "dev_id": pl.String,
            "team": pl.String,
            "event_type": "coding" if False else pl.String,
            "ts": pl.Datetime,
        }
    )
    out = flow_blocks(empty)
    assert out.height == 0