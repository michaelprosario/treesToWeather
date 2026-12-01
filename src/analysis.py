"""
Comparative analysis of temperature data from two locations.

Functions here expect the merged DataFrame produced by
``data_processing.merge_location_data`` / ``calculate_comparison_metrics``.
"""

from typing import Dict

import numpy as np
import pandas as pd
from scipy import stats

SEASONS = {
    12: "Winter", 1: "Winter", 2: "Winter",
    3: "Spring", 4: "Spring", 5: "Spring",
    6: "Summer", 7: "Summer", 8: "Summer",
    9: "Fall", 10: "Fall", 11: "Fall",
}
SEASON_ORDER = ["Winter", "Spring", "Summer", "Fall"]


def correlation_analysis(merged_df: pd.DataFrame, max_lag: int = 3) -> Dict[str, object]:
    """Pearson correlation, linear regression, and lagged correlations (A leads B by N days)."""
    a = merged_df["temperature_avg_a"]
    b = merged_df["temperature_avg_b"]
    pearson_r, p_value = stats.pearsonr(a, b)
    reg = stats.linregress(a, b)
    lags = {lag: a.corr(b.shift(-lag)) for lag in range(-max_lag, max_lag + 1)}
    return {
        "pearson_r": pearson_r,
        "p_value": p_value,
        "slope": reg.slope,
        "intercept": reg.intercept,
        "r_squared": reg.rvalue ** 2,
        "lag_correlations": lags,
    }


def difference_analysis(merged_df: pd.DataFrame, top_n: int = 5) -> Dict[str, object]:
    """Statistics on the daily difference (B - A) and the most divergent days."""
    diff = merged_df["temperature_avg_b"] - merged_df["temperature_avg_a"]
    return {
        "mean_difference": diff.mean(),
        "mean_absolute_difference": diff.abs().mean(),
        "std_difference": diff.std(),
        "max_difference": diff.abs().max(),
        "identical_days_pct": float((diff.abs() < 0.05).mean() * 100),
        "most_divergent_days": diff.reindex(diff.abs().sort_values(ascending=False).index).head(top_n),
        "monthly_mean_difference": diff.groupby(diff.index.month).mean(),
    }


def seasonal_analysis(merged_df: pd.DataFrame) -> pd.DataFrame:
    """Mean/std temperature per season for both locations."""
    df = merged_df.copy()
    df["season"] = pd.Categorical(df.index.month.map(SEASONS), categories=SEASON_ORDER, ordered=True)
    out = df.groupby("season", observed=True).agg(
        mean_a=("temperature_avg_a", "mean"),
        mean_b=("temperature_avg_b", "mean"),
        std_a=("temperature_avg_a", "std"),
        std_b=("temperature_avg_b", "std"),
    )
    out["difference"] = out["mean_b"] - out["mean_a"]
    return out


def monthly_averages(merged_df: pd.DataFrame) -> pd.DataFrame:
    """Average daily temperature by calendar month for both locations."""
    grouped = merged_df.groupby(merged_df.index.month)[["temperature_avg_a", "temperature_avg_b"]].mean()
    grouped.index.name = "month"
    return grouped


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Great-circle distance between two points in kilometres."""
    p1, p2 = np.radians(lat1), np.radians(lat2)
    dphi, dlmb = p2 - p1, np.radians(lon2 - lon1)
    h = np.sin(dphi / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(dlmb / 2) ** 2
    return float(2 * 6371.0088 * np.arcsin(np.sqrt(h)))
