import pandas as pd
import plotly.express as px

WEEKDAY_ORDER = [
    "Monday", "Tuesday", "Wednesday", "Thursday",
    "Friday", "Saturday", "Sunday",
]

def build_hourly_heatmap(df: pd.DataFrame):
    data = df.copy()
    if "weekday" in data.columns and "start_hour" in data.columns:
        pivot = (
            data.pivot_table(
                index="weekday",
                columns="start_hour",
                values="session_id" if "session_id" in data.columns else data.columns[0],
                aggfunc="count",
                fill_value=0,
            )
            .reindex(WEEKDAY_ORDER)
        )
        fig = px.imshow(
            pivot,
            labels=dict(x="Start Hour", y="Weekday", color="Sessions"),
            title="Hourly Session Heatmap (Week 2 - Chart 1)",
            aspect="auto",
        )
        return fig
    return None
