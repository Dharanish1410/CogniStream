from datetime import timedelta
import polars as pl


def flow_blocks(df: pl.DataFrame) -> pl.DataFrame:
    df = df.sort("dev_id", "ts").with_columns(
        interrupts=pl.col("event_type")
        .is_in(["slack_message", "ci_alert"])
        .cum_sum()
        .over("dev_id")
    )
    return (
        df.filter(pl.col("event_type") == "coding")
        .with_columns(
            new_block=(
                (pl.col("ts").diff().over("dev_id") > timedelta(minutes=5))
                | (pl.col("interrupts").diff().over("dev_id") > 0)
            ).fill_null(True)
        )
        .with_columns(block_id=pl.col("new_block").cum_sum().over("dev_id"))
        .group_by("dev_id", "team", "block_id")
        .agg(start=pl.col("ts").min(), end=pl.col("ts").max())
        .with_columns(minutes=(pl.col("end") - pl.col("start")).dt.total_minutes())
        .with_columns(is_flow=pl.col("minutes") >= 90)
    )
