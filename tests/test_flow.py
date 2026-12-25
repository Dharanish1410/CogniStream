from datetime import datetime, timedelta
import polars as pl

from transform.flow import flow_blocks


def test_slack_and_ci_alert_break_flow_blocks():
    t0 = datetime(2026, 12, 22, 10, 0, 0)
    df = pl.DataFrame(
        [
            {"dev_id": "d1", "team": "Team A", "event_type": "coding", "ts": t0},
            {"dev_id": "d1", "team": "Team A", "event_type": "coding", "ts": t0 + timedelta(minutes=60)},
            {"dev_id": "d1", "team": "Team A", "event_type": "slack_message", "ts": t0 + timedelta(minutes=65)},
            {"dev_id": "d1", "team": "Team A", "event_type": "coding", "ts": t0 + timedelta(minutes=70)},
            {"dev_id": "d1", "team": "Team A", "event_type": "coding", "ts": t0 + timedelta(minutes=170)},
            {"dev_id": "d1", "team": "Team A", "event_type": "ci_alert", "ts": t0 + timedelta(minutes=175)},
            {"dev_id": "d1", "team": "Team A", "event_type": "coding", "ts": t0 + timedelta(minutes=180)},
            {"dev_id": "d1", "team": "Team A", "event_type": "coding", "ts": t0 + timedelta(minutes=210)},
        ]
    )

    out = flow_blocks(df).sort("block_id")
    assert out.height == 3
    assert out["minutes"].to_list() == [60.0, 100.0, 30.0]
    assert out["is_flow"].to_list() == [False, True, False]


def test_gap_over_five_minutes_breaks_flow_block():
    t0 = datetime(2026, 12, 22, 11, 0, 0)
    df = pl.DataFrame(
        [
            {"dev_id": "d2", "team": "Team B", "event_type": "coding", "ts": t0},
            {"dev_id": "d2", "team": "Team B", "event_type": "coding", "ts": t0 + timedelta(minutes=4)},
            {"dev_id": "d2", "team": "Team B", "event_type": "coding", "ts": t0 + timedelta(minutes=12)},
            {"dev_id": "d2", "team": "Team B", "event_type": "coding", "ts": t0 + timedelta(minutes=107)},
        ]
    )

    out = flow_blocks(df).sort("block_id")
    assert out.height == 2
    assert out["minutes"].to_list() == [4.0, 95.0]
    assert out["is_flow"].to_list() == [False, True]