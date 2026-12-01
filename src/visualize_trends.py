"""
Visualization functions for temperature analysis.

Creates interactive and static plots for temperature trend analysis.
"""

import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import plotly.express as px
from typing import Tuple, Optional


def plot_temperature_trend_plotly(
    df: pd.DataFrame,
    title: str = "Annual Temperature Trend",
    show_moving_avg: bool = True
) -> go.Figure:
    """
    Create an interactive temperature trend plot using Plotly.
    
    Args:
        df (pd.DataFrame): DataFrame with temperature data
        title (str): Plot title
        show_moving_avg (bool): Whether to show moving average lines
    
    Returns:
        plotly.graph_objects.Figure: Interactive Plotly figure
    
    Example:
        >>> fig = plot_temperature_trend_plotly(df)
        >>> fig.show()
    """
    
    fig = go.Figure()
    
    # Add temperature range (min-max band)
    fig.add_trace(go.Scatter(
        x=df.index,
        y=df["temperature_max"],
        fill=None,
        mode="lines",
        line_color="rgba(0,0,0,0)",
        showlegend=False,
        name="Max"
    ))
    
    fig.add_trace(go.Scatter(
        x=df.index,
        y=df["temperature_min"],
        fill="tonexty",
        mode="lines",
        line_color="rgba(0,0,0,0)",
        name="Min-Max Range",
        fillcolor="rgba(0,100,200,0.2)"
    ))
    
    # Add average temperature line
    fig.add_trace(go.Scatter(
        x=df.index,
        y=df["temperature_avg"],
        mode="lines",
        name="Daily Average",
        line=dict(color="rgb(0,100,200)", width=2)
    ))
    
    # Add moving averages if present
    if show_moving_avg and "temp_ma_7d" in df.columns:
        fig.add_trace(go.Scatter(
            x=df.index,
            y=df["temp_ma_7d"],
            mode="lines",
            name="7-Day Moving Avg",
            line=dict(color="rgb(255,100,0)", width=2, dash="dash")
        ))
    
    if show_moving_avg and "temp_ma_30d" in df.columns:
        fig.add_trace(go.Scatter(
            x=df.index,
            y=df["temp_ma_30d"],
            mode="lines",
            name="30-Day Moving Avg",
            line=dict(color="rgb(255,0,0)", width=2, dash="dash")
        ))
    
    # Update layout
    fig.update_layout(
        title=title,
        xaxis_title="Date",
        yaxis_title="Temperature (°C)",
        hovermode="x unified",
        template="plotly_white",
        height=600,
        font=dict(size=12)
    )
    
    return fig


def plot_temperature_matplotlib(
    df: pd.DataFrame,
    figsize: Tuple[int, int] = (14, 6)
) -> Tuple[plt.Figure, plt.Axes]:
    """
    Create a static temperature plot using Matplotlib.
    
    Args:
        df (pd.DataFrame): DataFrame with temperature data
        figsize (tuple): Figure size (width, height)
    
    Returns:
        Tuple[plt.Figure, plt.Axes]: Matplotlib figure and axis objects
    
    Example:
        >>> fig, ax = plot_temperature_matplotlib(df)
        >>> plt.savefig("temperature_trend.png")
    """
    
    fig, ax = plt.subplots(figsize=figsize)
    
    # Plot temperature range
    ax.fill_between(
        df.index,
        df["temperature_min"],
        df["temperature_max"],
        alpha=0.3,
        label="Min-Max Range",
        color="blue"
    )
    
    # Plot average temperature
    ax.plot(df.index, df["temperature_avg"], 
            label="Daily Average", linewidth=2, color="darkblue")
    
    # Plot moving averages if present
    if "temp_ma_7d" in df.columns:
        ax.plot(df.index, df["temp_ma_7d"], 
                label="7-Day Moving Average", linestyle="--", 
                linewidth=2, color="orange", alpha=0.8)
    
    if "temp_ma_30d" in df.columns:
        ax.plot(df.index, df["temp_ma_30d"], 
                label="30-Day Moving Average", linestyle="--", 
                linewidth=2, color="red", alpha=0.8)
    
    # Formatting
    ax.set_xlabel("Date", fontsize=12)
    ax.set_ylabel("Temperature (°C)", fontsize=12)
    ax.set_title("Annual Temperature Trend", fontsize=14, fontweight="bold")
    ax.legend(loc="best", fontsize=10)
    ax.grid(True, alpha=0.3)
    fig.autofmt_xdate()
    
    plt.tight_layout()
    
    return fig, ax


def plot_monthly_comparison(df: pd.DataFrame, monthly_summary: pd.DataFrame) -> go.Figure:
    """
    Create a monthly temperature comparison chart.
    
    Args:
        df (pd.DataFrame): Original temperature DataFrame
        monthly_summary (pd.DataFrame): Monthly summary from get_monthly_summary()
    
    Returns:
        plotly.graph_objects.Figure: Interactive comparison figure
    
    Example:
        >>> from data_processing import get_monthly_summary
        >>> monthly = get_monthly_summary(df)
        >>> fig = plot_monthly_comparison(df, monthly)
        >>> fig.show()
    """
    
    fig = go.Figure()
    
    # Add bar chart for monthly averages
    fig.add_trace(go.Bar(
        x=monthly_summary["month"],
        y=monthly_summary["temp_avg"],
        name="Monthly Average",
        marker_color="rgb(0,100,200)"
    ))
    
    # Update layout
    fig.update_layout(
        title="Monthly Temperature Comparison",
        xaxis_title="Month",
        yaxis_title="Temperature (°C)",
        hovermode="x",
        template="plotly_white",
        height=400,
        showlegend=True
    )
    
    return fig


def create_summary_statistics_plot(
    df: pd.DataFrame,
    stats: dict,
    figsize: Tuple[int, int] = (10, 4)
) -> plt.Figure:
    """
    Create a text-based statistics summary visualization.
    
    Args:
        df (pd.DataFrame): Temperature DataFrame
        stats (dict): Statistics dictionary from get_statistics()
        figsize (tuple): Figure size
    
    Returns:
        plt.Figure: Figure with statistics text
    
    Example:
        >>> from data_processing import get_statistics
        >>> stats = get_statistics(df)
        >>> fig = create_summary_statistics_plot(df, stats)
        >>> plt.show()
    """
    
    fig, ax = plt.subplots(figsize=figsize)
    ax.axis("off")
    
    # Create statistics text
    stats_text = f"""
    ANNUAL TEMPERATURE STATISTICS
    {'='*40}
    
    Average Temperature:        {stats['annual_avg']:.1f}°C
    Minimum Temperature:        {stats['annual_min']:.1f}°C
    Maximum Temperature:        {stats['annual_max']:.1f}°C
    Temperature Range:          {stats['temp_range']:.1f}°C
    Standard Deviation:         {stats['std_deviation']:.1f}°C
    
    Coldest Day:               {stats['coldest_day']}
    Warmest Day:               {stats['warmest_day']}
    {'='*40}
    Total Days Recorded:        {len(df)}
    """
    
    ax.text(0.1, 0.5, stats_text, transform=ax.transAxes,
            fontsize=11, verticalalignment="center",
            fontfamily="monospace",
            bbox=dict(boxstyle="round", facecolor="wheat", alpha=0.5))
    
    return fig


def plot_heatmap_by_month(df: pd.DataFrame) -> go.Figure:
    """
    Create a calendar heatmap showing temperature variations by month.
    
    Args:
        df (pd.DataFrame): Temperature DataFrame with date index
    
    Returns:
        plotly.graph_objects.Figure: Heatmap figure
    
    Example:
        >>> fig = plot_heatmap_by_month(df)
        >>> fig.show()
    """
    
    df_copy = df.reset_index()
    df_copy["month"] = df_copy["date"].dt.month
    df_copy["day"] = df_copy["date"].dt.day
    
    fig = go.Figure(data=go.Heatmap(
        z=df_copy["temperature_avg"],
        x=df_copy["day"],
        y=df_copy["month"],
        colorscale="RdYlBu_r",
        colorbar=dict(title="Temperature (°C)")
    ))
    
    fig.update_layout(
        title="Temperature Heatmap (Day × Month)",
        xaxis_title="Day of Month",
        yaxis_title="Month",
        height=400,
        template="plotly_white"
    )
    
    return fig
