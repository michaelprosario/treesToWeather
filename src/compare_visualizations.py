"""
Comparative visualizations for two locations.

All functions take the merged DataFrame from
``data_processing.calculate_comparison_metrics`` and return a Plotly figure.
"""

import calendar

import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

COLOR_A = "#1f77b4"
COLOR_B = "#d62728"


def plot_comparison_overlay(df: pd.DataFrame, name_a: str, name_b: str) -> go.Figure:
    """Both daily average temperature lines (with 30-day trend) on one axis."""
    fig = go.Figure()
    for loc, name, color, dash in (("a", name_a, COLOR_A, "solid"), ("b", name_b, COLOR_B, "dot")):
        fig.add_trace(go.Scatter(x=df.index, y=df[f"temperature_avg_{loc}"], name=f"{name} (daily)",
                                 mode="lines", line=dict(color=color, width=1, dash=dash), opacity=0.45))
        if "ma_30_" + loc in df:
            fig.add_trace(go.Scatter(x=df.index, y=df[f"ma_30_{loc}"], name=f"{name} (30-day trend)",
                                     mode="lines", line=dict(color=color, width=3, dash=dash)))
    fig.update_layout(title="Daily Average Temperature: Location A vs Location B",
                      xaxis_title="Date", yaxis_title="Temperature (°C)",
                      hovermode="x unified", template="plotly_white", height=500)
    return fig


def plot_side_by_side(df: pd.DataFrame, name_a: str, name_b: str) -> go.Figure:
    """Two stacked subplots with a shared time axis and identical y-scale."""
    fig = make_subplots(rows=2, cols=1, shared_xaxes=True, shared_yaxes=True,
                        subplot_titles=(name_a, name_b), vertical_spacing=0.08)
    for row, (loc, color) in enumerate((("a", COLOR_A), ("b", COLOR_B)), start=1):
        fig.add_trace(go.Scatter(x=df.index, y=df[f"temperature_min_{loc}"], mode="lines",
                                 line=dict(width=0), showlegend=False, hoverinfo="skip"), row=row, col=1)
        fig.add_trace(go.Scatter(x=df.index, y=df[f"temperature_max_{loc}"], mode="lines", fill="tonexty",
                                 line=dict(width=0), fillcolor="rgba(150,150,150,0.2)",
                                 name="Min-max range", showlegend=(row == 1), hoverinfo="skip"), row=row, col=1)
        fig.add_trace(go.Scatter(x=df.index, y=df[f"temperature_avg_{loc}"], mode="lines",
                                 line=dict(color=color, width=1.5), name=f"Avg ({loc.upper()})"), row=row, col=1)
    fig.update_yaxes(title_text="°C")
    fig.update_layout(title="Side-by-Side Temperature Trends", template="plotly_white", height=650)
    return fig


def plot_difference_trend(df: pd.DataFrame, name_a: str, name_b: str) -> go.Figure:
    """Daily difference (B - A), colored by sign, with a 30-day trend."""
    colors = np.where(df["difference"] >= 0, COLOR_B, COLOR_A)
    fig = go.Figure(go.Bar(x=df.index, y=df["difference"], marker_color=colors, name="Daily difference"))
    if "difference_ma_30" in df:
        fig.add_trace(go.Scatter(x=df.index, y=df["difference_ma_30"], mode="lines",
                                 line=dict(color="black", width=2), name="30-day trend"))
    fig.update_layout(title=f"Temperature Difference ({name_b} minus {name_a})",
                      xaxis_title="Date", yaxis_title="Difference (°C)",
                      template="plotly_white", height=420)
    return fig


def plot_correlation_scatter(df: pd.DataFrame, corr: dict, name_a: str, name_b: str) -> go.Figure:
    """Scatter of A vs B daily averages with the regression line."""
    x = df["temperature_avg_a"]
    xs = np.array([x.min(), x.max()])
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=x, y=df["temperature_avg_b"], mode="markers", name="Days",
                             marker=dict(color=COLOR_A, size=5, opacity=0.6)))
    fig.add_trace(go.Scatter(x=xs, y=corr["slope"] * xs + corr["intercept"], mode="lines",
                             name=f"Fit (r = {corr['pearson_r']:.4f})", line=dict(color="black")))
    fig.update_layout(title="Correlation of Daily Average Temperatures",
                      xaxis_title=f"{name_a} (°C)", yaxis_title=f"{name_b} (°C)",
                      template="plotly_white", height=450)
    return fig


def plot_monthly_comparison(monthly: pd.DataFrame, name_a: str, name_b: str) -> go.Figure:
    """Grouped bars of average monthly temperature."""
    months = [calendar.month_abbr[m] for m in monthly.index]
    fig = go.Figure([
        go.Bar(x=months, y=monthly["temperature_avg_a"], name=name_a, marker_color=COLOR_A),
        go.Bar(x=months, y=monthly["temperature_avg_b"], name=name_b, marker_color=COLOR_B),
    ])
    fig.update_layout(barmode="group", title="Average Monthly Temperature",
                      yaxis_title="Temperature (°C)", template="plotly_white", height=420)
    return fig


def plot_distribution_comparison(df: pd.DataFrame, name_a: str, name_b: str) -> go.Figure:
    """Histogram and box plot of daily average temperatures."""
    fig = make_subplots(rows=1, cols=2, subplot_titles=("Histogram", "Box plot"))
    for loc, name, color in (("a", name_a, COLOR_A), ("b", name_b, COLOR_B)):
        col = df[f"temperature_avg_{loc}"]
        fig.add_trace(go.Histogram(x=col, name=name, marker_color=color, opacity=0.6), row=1, col=1)
        fig.add_trace(go.Box(y=col, name=name, marker_color=color, showlegend=False), row=1, col=2)
    fig.update_layout(barmode="overlay", title="Distribution of Daily Average Temperatures",
                      template="plotly_white", height=420)
    fig.update_xaxes(title_text="°C", row=1, col=1)
    fig.update_yaxes(title_text="°C", row=1, col=2)
    return fig
