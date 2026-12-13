import os
import re
from typing import Any

import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from src.database import get_db_connection

_CODE_FENCE = re.compile(r"^```[a-zA-Z]*\s*|\s*```$")


def clean_sql_text(sql_text: str) -> str:
    """Removes surrounding markdown code fences (e.g. ```sql ... ```) from LLM output.

    Note: ``str.strip("```sql")`` strips *characters*, not a prefix, and would corrupt
    queries such as ``select ... from sales``; a regex is used instead.
    """
    return _CODE_FENCE.sub("", sql_text.strip()).strip()


def execute_sql_query(sql_query: str) -> tuple[bool, Any]:
    """
    Executes SQL query against DuckDB.
    Returns (True, DataFrame) on success, or (False, error_message) on failure for self-correction.
    """
    conn = get_db_connection()
    try:
        df = conn.execute(clean_sql_text(sql_query)).df()
        return True, df
    except Exception as e:
        return False, str(e)
    finally:
        conn.close()


def generate_multi_chart_dashboard(
    df: pd.DataFrame, dashboard_title: str, output_path: str = "outputs/dashboard.html"
) -> str:
    """
    Generates a clean, highly readable multi-chart executive dashboard with a professional white background.
    Safely handles empty dataframes to prevent blank charts.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Fallback if dataframe is empty
    if df is None or df.empty or len(df.columns) < 2:
        df = pd.DataFrame({"status": ["No Data / Invalid Query Result"], "value": [1]})

    col_x = df.columns[0]
    col_y = df.columns[1] if len(df.columns) > 1 else df.columns[0]

    # Create a 2x2 subplot layout dashboard with clean white theme
    fig = make_subplots(
        rows=2,
        cols=2,
        subplot_titles=(
            f"Primary Metric Analysis: {col_y} by {col_x}",
            "Proportional Distribution",
            "Cumulative / Trend Trajectory",
            "Data Summary Overview Table",
        ),
        specs=[[{"type": "bar"}, {"type": "pie"}], [{"type": "scatter"}, {"type": "table"}]],
    )

    # 1. Subplot 1: Clean Professional Bar Chart
    fig.add_trace(
        go.Bar(
            x=df[col_x],
            y=df[col_y] if len(df.columns) > 1 else [1] * len(df),
            name="Metric Value",
            marker_color="#2563eb",
            text=df[col_y] if len(df.columns) > 1 else None,
            textposition="auto",
        ),
        row=1,
        col=1,
    )

    # 2. Subplot 2: Pie Chart
    fig.add_trace(
        go.Pie(
            labels=df[col_x],
            values=df[col_y] if len(df.columns) > 1 else [1] * len(df),
            name="Share",
            hole=0.3,
            marker=dict(colors=["#3b82f6", "#10b981", "#f59e0b", "#ef4444", "#8b5cf6"]),
        ),
        row=1,
        col=2,
    )

    # 3. Subplot 3: High-Contrast Trend Line Chart
    fig.add_trace(
        go.Scatter(
            x=df[col_x],
            y=df[col_y] if len(df.columns) > 1 else [1] * len(df),
            mode="lines+markers",
            line=dict(color="#059669", width=3),
            marker=dict(size=8),
            name="Trajectory",
        ),
        row=2,
        col=1,
    )

    # 4. Subplot 4: Clean Data Table View
    fig.add_trace(
        go.Table(
            header=dict(
                values=[str(c).replace("_", " ").title() for c in df.columns],
                fill_color="#1e293b",
                font=dict(color="white", size=12),
                align="left",
            ),
            cells=dict(
                values=[df[col] for col in df.columns],
                fill_color="#f8fafc",
                font=dict(color="#0f172a", size=11),
                align="left",
            ),
        ),
        row=2,
        col=2,
    )

    # Apply professional Light/White Theme layout settings
    fig.update_layout(
        title_text=f"📊 Executive Intelligence Dashboard: {dashboard_title}",
        title_font=dict(size=20, color="#0f172a", family="Arial, sans-serif"),
        template="plotly_white",
        paper_bgcolor="#ffffff",
        plot_bgcolor="#ffffff",
        height=900,
        showlegend=False,
        margin=dict(t=100, b=50, l=50, r=50),
    )

    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor="#e2e8f0")
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor="#e2e8f0")

    fig.write_html(output_path)
    return output_path
