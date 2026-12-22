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


def load_blocks(day: str) -> pl.DataFrame:
    q = f"""
        SELECT event_id, dev_id, team, source, event_type, ts
        FROM events FINAL
        WHERE toDate(ts) = '{day}'
    """
    rows = ch_client().query(q).result_rows
    if not rows:
        return pl.DataFrame()
    df = pl.DataFrame(
        rows,
        schema=["event_id", "dev_id", "team", "source", "event_type", "ts"],
        orient="row",
    )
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
