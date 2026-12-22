import os
import polars as pl
import clickhouse_connect

def client():
    return clickhouse_connect.get_client(
        host=os.getenv("CH_HOST", "localhost"),
        password=os.getenv("CH_PASSWORD", "cogni123"),
    )

def load(day: str, data_dir: str = "data"):
    df = (
        pl.read_json(f"{data_dir}/{day}.json")
        .with_columns(pl.col("ts").str.to_datetime())
        .drop_nulls()
        .unique(subset="event_id")
    )
    ch = client()
    ch.command("""
        CREATE TABLE IF NOT EXISTS events (
            event_id String, dev_id String,
            team LowCardinality(String), source LowCardinality(String),
            event_type LowCardinality(String), ts DateTime('UTC')
        )
        ENGINE = ReplacingMergeTree
        PARTITION BY toYYYYMM(ts)
        ORDER BY (team, dev_id, ts, event_id)
    """)
    ch.command(f"ALTER TABLE events DELETE WHERE toDate(ts) = '{day}'", settings={"mutations_sync": 1})
    ch.insert_arrow(
        "events",
        df.select(
            "event_id", "dev_id", "team", "source", "event_type",
            pl.col("ts").dt.replace_time_zone("UTC"),
        ).to_arrow(compat_level=pl.CompatLevel.oldest()),
    )

if __name__ == "__main__":
    load("2026-12-22", "data")
    print("Loaded 2026-12-22 into ClickHouse")
