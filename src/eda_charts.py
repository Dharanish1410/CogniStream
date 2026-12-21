import pandas as pd
import plotly.express as px

WEEKDAY_ORDER = [
    "Monday", "Tuesday", "Wednesday", "Thursday",
    "Friday", "Saturday", "Sunday",
]

def build_hourly_heatmap(df: pd.DataFrame):
    data = df.copy()
    if "date" in data.columns and "start_time" in data.columns:
        data["weekday"] = pd.to_datetime(data["date"]).dt.day_name()
        data["start_hour"] = pd.to_datetime(
            data["start_time"].astype(str), format="mixed"
        ).dt.hour
    if "weekday" in data.columns and "start_hour" in data.columns:
        value_col = "session_id" if "session_id" in data.columns else data.columns[0]
        pivot = (
            data.pivot_table(
                index="weekday",
                columns="start_hour",
                values=value_col,
                aggfunc="count",
                fill_value=0,
            )
            .reindex(WEEKDAY_ORDER)
            .fillna(0)
        )
        fig = px.imshow(
            pivot,
            labels=dict(x="Start Hour", y="Weekday", color="Sessions"),
            title="Hourly Session Heatmap (Week 2 - Chart 1)",
            aspect="auto",
        )
        return fig
    return None

def build_cognitive_load_histogram(df: pd.DataFrame):
    col = "cognitive_load_score" if "cognitive_load_score" in df.columns else None
    if col is None:
        return None
    fig = px.histogram(
        df,
        x=col,
        nbins=30,
        title="Cognitive Load Score Distribution (Week 2 - Chart 2)",
        labels={col: "Cognitive Load Score"},
    )
    return fig

def build_cognitive_load_histogram(df: pd.DataFrame):
    col = "cognitive_load_score" if "cognitive_load_score" in df.columns else None
    if col is None:
        return None
    fig = px.histogram(
        df,
        x=col,
        nbins=30,
        title="Cognitive Load Score Distribution (Week 2 - Chart 2)",
        labels={col: "Cognitive Load Score"},
    )
    return fig
