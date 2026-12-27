
"""
CogniStream: Flow-State & Cognitive Load Dashboard (3D midnight theme)

Run from project root:
    python -m streamlit run dashboard/app.py

Reads:
    data/processed/scored_sessions.csv
    data/processed/clean.csv
"""

from contextlib import contextmanager
from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parent.parent

if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


# --------------------------------------------------
# THEME
# --------------------------------------------------

BG = "#0E1424"
CARD = "#161E33"
INK = "#E8ECF6"
MUTED = "#8D98B3"
GRID = "#2A3558"

FLOW = "#3DDBB0"
LOAD = "#FFB84D"

st.set_page_config(
    page_title="CogniStream Analytics",
    page_icon="🌊",
    layout="wide"
)

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Manrope:wght@500;700;800&family=DM+Sans:wght@400;500&display=swap');

    html, body, [class*="css"] {{
        font-family: 'DM Sans', sans-serif;
    }}

    h1, h2, h3 {{
        font-family: 'Manrope', sans-serif !important;
        letter-spacing: -0.02em;
    }}

    .stApp {{
        background: radial-gradient(
            1200px 600px at 80% -10%,
            #1B2A4D 0%,
            {BG} 60%
        );
    }}

    header[data-testid="stHeader"] {{
        background: transparent;
    }}

    .block-container {{
        padding-top: 2rem;
        max-width: 1400px;
    }}

    section[data-testid="stSidebar"] {{
        background: {CARD};
    }}

    .hero h1 {{
        font-size: 2.4rem;
        font-weight: 800;
        margin: 0;
    }}

    .hero p {{
        color: {MUTED};
        margin: .3rem 0 1.2rem;
    }}

    .kpis {{
        perspective: 900px;
    }}

    .kpi {{
        background: linear-gradient(145deg, #1C2745, {CARD});
        border: 1px solid {GRID};
        border-radius: 18px;
        padding: 1.1rem 1.3rem;
        transform: rotateX(6deg) rotateY(-5deg);
        transform-origin: center;
        box-shadow: 0 18px 30px -12px rgba(0,0,0,.6),
                    inset 0 1px 0 rgba(255,255,255,.06);
        transition: transform .25s ease;
    }}

    .kpi:hover {{
        transform: rotateX(0) rotateY(0) translateY(-4px);
    }}

    .kpi .label {{
        color: {MUTED};
        font-size: .85rem;
    }}

    .kpi .value {{
        font-family: 'Manrope', sans-serif;
        font-size: 2.1rem;
        font-weight: 800;
    }}

    .kpi .bar {{
        height: 6px;
        border-radius: 6px;
        background: {GRID};
        margin-top: .6rem;
        overflow: hidden;
    }}

    .kpi .bar span {{
        display: block;
        height: 100%;
        border-radius: 6px;
    }}

    [class*="st-key-panel-"] {{
        background: {CARD};
        border: 1px solid {GRID};
        border-radius: 18px;
        padding: .6rem .8rem;
        box-shadow: 0 18px 40px -18px rgba(0,0,0,.7);
    }}

    .panel-head h3 {{
        font-size: 1.1rem;
        margin: 0;
    }}

    .panel-head .sub {{
        color: {MUTED};
        font-size: .85rem;
    }}
    </style>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# DATA PATHS
# --------------------------------------------------

data_path = ROOT_DIR / "data" / "processed" / "scored_sessions.csv"
clean_path = ROOT_DIR / "data" / "processed" / "clean.csv"


# --------------------------------------------------
# DATA LOADING
# --------------------------------------------------

@st.cache_data
def load_data(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)

    if "date" in df.columns:
        df["date"] = pd.to_datetime(
            df["date"],
            errors="coerce"
        )
        df["weekday"] = df["date"].dt.day_name()

    if "start_time" in df.columns:
        df["hour"] = pd.to_datetime(
            df["start_time"],
            format="mixed",
            errors="coerce"
        ).dt.hour

    return df


if not data_path.exists():
    st.error(
        f"Can't find {data_path}. "
        "Please confirm that scored_sessions.csv exists."
    )
    st.stop()


df = load_data(data_path)

required_columns = {
    "task_type",
    "developer_id",
    "flow_state_score",
    "cognitive_load_index"
}

missing_columns = required_columns - set(df.columns)

if missing_columns:
    st.error(
        "Required columns missing: "
        + ", ".join(sorted(missing_columns))
    )
    st.stop()


# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

with st.sidebar:
    st.markdown("### Filters")

    tasks_all = sorted(df["task_type"].dropna().unique())
    devs_all = sorted(df["developer_id"].dropna().unique())

    tasks = st.multiselect(
        "Task Type",
        tasks_all,
        default=tasks_all
    )

    devs = st.multiselect(
        "Developer ID",
        devs_all,
        default=devs_all
    )


f = df[
    df["task_type"].isin(tasks)
    & df["developer_id"].isin(devs)
]

if f.empty:
    st.warning(
        "No sessions match these filters. "
        "Add more task types or developers."
    )
    st.stop()


# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------

st.markdown(
    """
    <div class="hero">
        <h1>CogniStream</h1>
        <p>
            How deeply your team focuses,
            and what it costs them.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

hf = (f["flow_state_score"] >= 70).mean() * 100

kpis = [
    (
        "Sessions",
        f"{len(f):,}",
        min(len(f) / len(df) * 100, 100),
        INK
    ),
    (
        "Avg flow state",
        f"{f['flow_state_score'].mean():.1f}",
        f["flow_state_score"].mean(),
        FLOW
    ),
    (
        "Avg cognitive load",
        f"{f['cognitive_load_index'].mean():.1f}",
        f["cognitive_load_index"].mean(),
        LOAD
    ),
    (
        "High-flow sessions (70+)",
        f"{hf:.1f}%",
        hf,
        FLOW
    )
]

cards = "".join(
    f"""
    <div class="kpi">
        <div class="label">{label}</div>
        <div class="value">{value}</div>
        <div class="bar">
            <span style="width:{percentage:.0f}%;background:{color}"></span>
        </div>
    </div>
    """
    for label, value, percentage, color in kpis
)

st.markdown(
    f"""
    <div class="kpis"
         style="display:grid;
                grid-template-columns:repeat(4,1fr);
                gap:1rem">
        {cards}
    </div>
    """,
    unsafe_allow_html=True
)

st.write("")


# --------------------------------------------------
# REUSABLE DASHBOARD HELPERS
# --------------------------------------------------

@contextmanager
def panel(title, sub):
    with st.container(
        border=True,
        key="panel-" + title.replace(" ", "-").lower()
    ):
        st.markdown(
            f"""
            <div class="panel-head">
                <h3>{title}</h3>
                <div class="sub">{sub}</div>
            </div>
            """,
            unsafe_allow_html=True
        )
        yield


def axis(title):
    return dict(
        title=title,
        backgroundcolor="rgba(0,0,0,0)",
        gridcolor=GRID,
        zerolinecolor=GRID,
        showbackground=False,
        color=MUTED
    )


def scene(xt, yt, zt, **kw):
    return dict(
        xaxis=axis(xt),
        yaxis=axis(yt),
        zaxis=axis(zt),
        camera=dict(
            eye=dict(x=1.6, y=1.6, z=0.9)
        ),
        **kw
    )


def base(fig, h=460):
    fig.update_layout(
        height=h,
        margin=dict(l=0, r=0, t=0, b=0),
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="DM Sans",
            color=INK
        ),
        legend=dict(
            orientation="h",
            y=1.02,
            title=None
        )
    )
    return fig


def box(x, y, h, color, name, w=0.6):
    vx = [
        x - w/2, x + w/2,
        x + w/2, x - w/2
    ] * 2

    vy = [
        y - w/2, y - w/2,
        y + w/2, y + w/2
    ] * 2

    vz = [0] * 4 + [h] * 4

    return go.Mesh3d(
        x=vx,
        y=vy,
        z=vz,
        color=color,
        name=name,
        showlegend=False,
        flatshading=True,
        i=[0, 0, 4, 4, 0, 0, 3, 3, 0, 0, 1, 1],
        j=[1, 2, 5, 6, 1, 5, 2, 6, 3, 7, 2, 6],
        k=[2, 3, 6, 7, 5, 4, 6, 7, 7, 4, 6, 5],
        lighting=dict(
            ambient=.55,
            diffuse=.9,
            specular=.3
        ),
        hovertemplate=(
            f"{name}<br>%{{z:.1f}}<extra></extra>"
        )
    )


cfg = {"displayModeBar": False}


# --------------------------------------------------
# 3D TASK TYPE CHART + FOCUS LANDSCAPE
# --------------------------------------------------

c1, c2 = st.columns(2)

with c1:
    with panel(
        "3D bars by task type",
        "Average flow and load, drag to rotate"
    ):
        t = f.groupby("task_type")[
            ["flow_state_score", "cognitive_load_index"]
        ].mean()

        fig = go.Figure()

        for xi, (task, row) in enumerate(t.iterrows()):
            fig.add_trace(
                box(
                    xi, 0,
                    row.flow_state_score,
                    FLOW,
                    f"{task} flow"
                )
            )

            fig.add_trace(
                box(
                    xi, 1,
                    row.cognitive_load_index,
                    LOAD,
                    f"{task} load"
                )
            )

        sc = scene("", "", "Score")

        sc["xaxis"].update(
            tickvals=list(range(len(t))),
            ticktext=list(t.index)
        )

        sc["yaxis"].update(
            tickvals=[0, 1],
            ticktext=["Flow", "Load"]
        )

        sc["zaxis"].update(range=[0, 100])
        sc["aspectratio"] = dict(x=1.4, y=.8, z=.7)

        fig.update_layout(scene=sc)

        st.plotly_chart(
            base(fig),
            width="stretch",
            config=cfg
        )


with c2:
    if {"hour", "weekday"} <= set(f.columns):
        with panel(
            "Focus landscape",
            "Flow score by weekday and start hour"
        ):
            order = [
                "Monday", "Tuesday", "Wednesday",
                "Thursday", "Friday", "Saturday",
                "Sunday"
            ]

            hm = f.pivot_table(
                index="weekday",
                columns="hour",
                values="flow_state_score",
                aggfunc="mean"
            ).reindex(order)

            hm = hm.fillna(hm.stack().mean())

            fig = go.Figure(
                go.Surface(
                    z=hm.values,
                    x=hm.columns,
                    y=order,
                    showscale=False,
                    colorscale=[
                        [0, "#16304A"],
                        [.5, "#1F8F83"],
                        [1, FLOW]
                    ],
                    lighting=dict(
                        ambient=.6,
                        diffuse=.8
                    )
                )
            )

            sc = scene("Start hour", "", "Flow")
            sc["aspectratio"] = dict(x=1.4, y=1, z=.6)

            fig.update_layout(scene=sc)

            st.plotly_chart(
                base(fig),
                width="stretch",
                config=cfg
            )


# --------------------------------------------------
# DEVELOPER-WISE SCORES
# --------------------------------------------------

with panel(
    "Developer-wise average scores",
    "Sorted by flow score"
):
    d = (
        f.groupby("developer_id")[
            ["flow_state_score", "cognitive_load_index"]
        ]
        .mean()
        .round(1)
        .sort_values(
            "flow_state_score",
            ascending=False
        )
        .reset_index()
    )

    d["developer_id"] = (
        "Dev " + d["developer_id"].astype(str)
    )

    d = d.melt(
        "developer_id",
        var_name="metric",
        value_name="score"
    )

    d["metric"] = d["metric"].map({
        "flow_state_score": "Flow state",
        "cognitive_load_index": "Cognitive load"
    })

    fig = px.bar(
        d,
        x="developer_id",
        y="score",
        color="metric",
        barmode="group",
        color_discrete_map={
            "Flow state": FLOW,
            "Cognitive load": LOAD
        }
    )

    fig.update_traces(marker_cornerradius=4)

    fig.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(
            title=None,
            showgrid=False,
            color=MUTED
        ),
        yaxis=dict(
            title=None,
            range=[0, 100],
            gridcolor=GRID,
            color=MUTED
        )
    )

    st.plotly_chart(
        base(fig, 340),
        width="stretch",
        config=cfg
    )


# --------------------------------------------------
# 3D SESSION SCATTER
# --------------------------------------------------

with panel(
    "Every session in 3D",
    "Flow, load and length of each session, coloured by task type"
):
    s = f.sample(
        min(len(f), 800),
        random_state=1
    )

    fig = px.scatter_3d(
        s,
        x="cognitive_load_index",
        y="session_minutes",
        z="flow_state_score",
        color="task_type",
        color_discrete_sequence=[
            FLOW,
            LOAD,
            "#7C8CFF",
            "#FF7A9A"
        ],
        opacity=.85
    )

    fig.update_traces(
        marker=dict(size=3.5)
    )

    sc = scene(
        "Cognitive load",
        "Session minutes",
        "Flow score"
    )

    sc["aspectratio"] = dict(
        x=1.2,
        y=1.2,
        z=.8
    )

    fig.update_layout(scene=sc)

    st.plotly_chart(
        base(fig, 560),
        width="stretch",
        config=cfg
    )


# --------------------------------------------------
# SCORED SESSIONS PREVIEW
# --------------------------------------------------

st.subheader("Scored Sessions Preview")

with st.container():
    st.dataframe(
        f.drop(
            columns=["hour", "weekday"],
            errors="ignore"
        ).head(25),
        width="stretch",
        hide_index=True,
        column_config={
            "flow_state_score": st.column_config.ProgressColumn(
                "Flow",
                min_value=0,
                max_value=100,
                format="%.1f"
            ),
            "cognitive_load_index": st.column_config.ProgressColumn(
                "Load",
                min_value=0,
                max_value=100,
                format="%.1f"
            ),
            "date": st.column_config.DateColumn("date")
        }
    )


# --------------------------------------------------
# WEEK 2: EXPLORATORY DATA ANALYSIS
# --------------------------------------------------

def render_week2_eda_section(
    filtered_scored_df: pd.DataFrame
):
    st.subheader("Week 2 - Exploratory Data Analysis")

    col1, col2 = st.columns(2)

    # Hourly session heatmap
    with col1:
        with panel(
            "Hourly session heatmap",
            "3D: taller bar = more sessions. Drag to rotate"
        ):
            if not clean_path.exists():
                st.warning("clean.csv not found.")

            else:
                clean_df = load_data(clean_path)

                if {
                    "task_type",
                    "developer_id"
                } <= set(clean_df.columns):

                    clean_df = clean_df[
                        clean_df["task_type"].isin(tasks)
                        & clean_df["developer_id"].isin(devs)
                    ]

                if (
                    {"hour", "weekday"} <= set(clean_df.columns)
                    and clean_df["hour"].notna().any()
                ):
                    order = [
                        "Monday", "Tuesday", "Wednesday",
                        "Thursday", "Friday", "Saturday",
                        "Sunday"
                    ]

                    counts = pd.crosstab(
                        clean_df["weekday"],
                        clean_df["hour"]
                    ).reindex(
                        order,
                        fill_value=0
                    )

                    top = max(
                        counts.values.max(),
                        1
                    )

                    fig = go.Figure()

                    for yi, day in enumerate(order):
                        for hour in counts.columns:
                            n = counts.loc[day, hour]

                            if n == 0:
                                continue

                            color = px.colors.sample_colorscale(
                                [
                                    [0, "#16304A"],
                                    [.5, "#1F8F83"],
                                    [1, FLOW]
                                ],
                                n / top
                            )[0]

                            fig.add_trace(
                                box(
                                    hour,
                                    yi,
                                    n,
                                    color,
                                    f"{day} {int(hour)}:00",
                                    w=0.7
                                )
                            )

                    sc = scene(
                        "Start hour",
                        "",
                        "Sessions"
                    )

                    sc["yaxis"].update(
                        tickvals=list(range(7)),
                        ticktext=[
                            day[:3] for day in order
                        ],
                        range=[6.5, -0.5]
                    )

                    sc["aspectratio"] = dict(
                        x=1.4,
                        y=1,
                        z=.7
                    )

                    fig.update_layout(scene=sc)

                    st.plotly_chart(
                        base(fig),
                        width="stretch",
                        config=cfg
                    )

                else:
                    st.info(
                        "Heatmap data unavailable for current columns."
                    )

    # Cognitive load distribution
    with col2:
        with panel(
            "Cognitive load distribution",
            "3D: filtered scored_sessions.csv"
        ):
            if "cognitive_load_index" in filtered_scored_df.columns:

                values = (
                    filtered_scored_df[
                        "cognitive_load_index"
                    ].dropna()
                )

                if values.empty:
                    st.info(
                        "No cognitive load values available."
                    )

                else:
                    counts, edges = np.histogram(
                        values,
                        bins=20,
                        range=(0, 100)
                    )

                    top = max(
                        counts.max(),
                        1
                    )

                    fig = go.Figure()

                    for left, right, n in zip(
                        edges[:-1],
                        edges[1:],
                        counts
                    ):
                        color = px.colors.sample_colorscale(
                            [
                                [0, "#7C8CFF"],
                                [1, LOAD]
                            ],
                            n / top
                        )[0]

                        fig.add_trace(
                            box(
                                (left + right) / 2,
                                0,
                                n,
                                color,
                                f"Load {left:.0f}-{right:.0f}",
                                w=4.2
                            )
                        )

                    sc = scene(
                        "Cognitive Load Index",
                        "",
                        "Sessions"
                    )

                    sc["yaxis"].update(
                        showticklabels=False,
                        range=[-8, 8]
                    )

                    sc["aspectratio"] = dict(
                        x=1.8,
                        y=.4,
                        z=.9
                    )

                    fig.update_layout(scene=sc)

                    st.plotly_chart(
                        base(fig),
                        width="stretch",
                        config=cfg
                    )

            else:
                st.info(
                    "Cognitive load column not found in scored_sessions.csv."
                )


# Render Week 2 EDA section
render_week2_eda_section(f)
