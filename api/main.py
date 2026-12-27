import os
import clickhouse_connect
import polars as pl
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from transform.flow import flow_blocks

app = FastAPI(title="CogniStream API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


def ch_client():
    return clickhouse_connect.get_client(
        host=os.getenv("CH_HOST", "localhost"),
        password=os.getenv("CH_PASSWORD", "cogni123"),
    )


def load_events(day: str) -> pl.DataFrame:
    q = f"""
        SELECT event_id, dev_id, team, source, event_type, ts
        FROM events FINAL
        WHERE toDate(ts) = '{day}'
    """
    rows = ch_client().query(q).result_rows
    if not rows:
        return pl.DataFrame()
    return pl.DataFrame(
        rows,
        schema=["event_id", "dev_id", "team", "source", "event_type", "ts"],
        orient="row",
    )


def load_blocks(day: str) -> pl.DataFrame:
    df = load_events(day)
    if df.is_empty():
        return pl.DataFrame()
    return flow_blocks(df)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/summary")
def summary(day: str = "2026-12-22"):
    blocks = load_blocks(day)
    if blocks.is_empty():
        return {"day": day, "total_blocks": 0, "flow_blocks": 0, "flow_minutes": 0.0}
    flow = blocks.filter(pl.col("is_flow"))
    return {
        "day": day,
        "total_blocks": blocks.height,
        "flow_blocks": flow.height,
        "flow_minutes": float(flow["minutes"].sum()) if flow.height else 0.0,
    }


@app.get("/developers")
def developers(day: str = "2026-12-22"):
    blocks = load_blocks(day)
    if blocks.is_empty():
        return {"day": day, "developers": []}
    agg = (
        blocks.group_by("dev_id", "team")
        .agg(
            total_blocks=pl.len(),
            flow_blocks=pl.col("is_flow").sum(),
            flow_minutes=pl.col("minutes").filter(pl.col("is_flow")).sum().fill_null(0.0),
        )
        .sort("flow_minutes", descending=True)
    )
    return {"day": day, "developers": agg.to_dicts()}


@app.get("/teams")
def teams(day: str = "2026-12-22"):
    blocks = load_blocks(day)
    if blocks.is_empty():
        return {"day": day, "teams": []}
    agg = (
        blocks.group_by("team")
        .agg(
            total_blocks=pl.len(),
            flow_blocks=pl.col("is_flow").sum(),
            flow_minutes=pl.col("minutes").filter(pl.col("is_flow")).sum().fill_null(0.0),
        )
        .sort("team")
    )
    return {"day": day, "teams": agg.to_dicts()}


@app.get("/interruptions")
def interruptions(day: str = "2026-12-22"):
    df = load_events(day)
    if df.is_empty():
        return {"day": day, "total_interruptions": 0, "by_type": [], "by_team": []}

    intr = df.filter(pl.col("event_type").is_in(["slack_message", "ci_alert"]))
    if intr.is_empty():
        return {"day": day, "total_interruptions": 0, "by_type": [], "by_team": []}

    by_type = (
        intr.group_by("event_type")
        .agg(count=pl.len())
        .sort("count", descending=True)
    )

    by_team = (
        intr.group_by("team")
        .agg(
            slack_messages=(pl.col("event_type") == "slack_message").sum(),
            ci_alerts=(pl.col("event_type") == "ci_alert").sum(),
            total_interruptions=pl.len(),
        )
        .with_columns(
            # Non-punitive estimate: ~15 min context-switching recovery per interruption
            est_context_switch_minutes=pl.col("total_interruptions") * 15
        )
        .sort("team")
    )

    return {
        "day": day,
        "total_interruptions": intr.height,
        "by_type": by_type.to_dicts(),
        "by_team": by_team.to_dicts(),
    }