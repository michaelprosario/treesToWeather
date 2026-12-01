"""
Data processing functions for temperature analysis.

Handles aggregation, smoothing, and statistical calculations on temperature data.
"""

import pandas as pd
import numpy as np
from typing import Dict, Tuple


def calculate_moving_averages(df: pd.DataFrame, windows: list = [7, 30]) -> pd.DataFrame:
    """
    Calculate moving averages for temperature trends.
    
    Args:
        df (pd.DataFrame): DataFrame with 'temperature_avg' column
        windows (list): Window sizes for moving averages (default: [7, 30] days)
    
    Returns:
        pd.DataFrame: Original DataFrame with new columns:
            - temp_ma_7d: 7-day moving average
            - temp_ma_30d: 30-day moving average
    
    Example:
        >>> df_ma = calculate_moving_averages(df)
        >>> print(df_ma.columns)
    """
    df_copy = df.copy()
    
    for window in windows:
        col_name = f"temp_ma_{window}d"
        df_copy[col_name] = df_copy["temperature_avg"].rolling(
            window=window, center=True
        ).mean()
    
    return df_copy


def get_statistics(df: pd.DataFrame) -> Dict[str, float]:
    """
    Calculate statistical summary of temperature data.
    
    Args:
        df (pd.DataFrame): DataFrame with temperature columns
    
    Returns:
        dict: Statistics including:
            - annual_avg: Average temperature for the year (°C)
            - annual_min: Coldest temperature recorded (°C)
            - annual_max: Warmest temperature recorded (°C)
            - std_deviation: Standard deviation (°C)
            - temp_range: Difference between max and min (°C)
            - coldest_day: Date of coldest temperature
            - warmest_day: Date of warmest temperature
    
    Example:
        >>> stats = get_statistics(df)
        >>> print(f"Annual average: {stats['annual_avg']:.1f}°C")
    """
    
    stats = {
        "annual_avg": df["temperature_avg"].mean(),
        "annual_min": df["temperature_min"].min(),
        "annual_max": df["temperature_max"].max(),
        "std_deviation": df["temperature_avg"].std(),
        "temp_range": df["temperature_max"].max() - df["temperature_min"].min(),
        "coldest_day": df["temperature_min"].idxmin().strftime("%Y-%m-%d"),
        "warmest_day": df["temperature_max"].idxmax().strftime("%Y-%m-%d"),
    }
    
    return stats


def get_monthly_summary(df: pd.DataFrame) -> pd.DataFrame:
    """
    Get monthly temperature summary statistics.
    
    Args:
        df (pd.DataFrame): DataFrame with date index and temperature columns
    
    Returns:
        pd.DataFrame: Monthly summary with columns:
            - month: Month name
            - temp_avg: Monthly average temperature
            - temp_min: Monthly minimum
            - temp_max: Monthly maximum
            - temp_range: Monthly temperature range
    
    Example:
        >>> monthly = get_monthly_summary(df)
        >>> print(monthly)
    """
    
    # Use 'ME' (month end) instead of 'M' for newer pandas versions
    try:
        monthly = df.resample("ME").agg({
            "temperature_avg": ["mean", "min", "max"],
            "temperature_min": "min",
            "temperature_max": "max"
        }).round(2)
    except ValueError:
        # Fallback for older pandas versions
        monthly = df.resample("M").agg({
            "temperature_avg": ["mean", "min", "max"],
            "temperature_min": "min",
            "temperature_max": "max"
        }).round(2)
    
    # Flatten column names
    monthly.columns = ["temp_avg", "temp_avg_min", "temp_avg_max", 
                       "temp_min", "temp_max"]
    
    # Calculate range
    monthly["temp_range"] = monthly["temp_max"] - monthly["temp_min"]
    
    # Add month name
    monthly["month"] = monthly.index.strftime("%B")
    
    return monthly[["month", "temp_avg", "temp_min", "temp_max", "temp_range"]]


def detect_anomalies(df: pd.DataFrame, threshold: float = 3.0) -> pd.DataFrame:
    """
    Detect temperature anomalies using z-score method.
    
    Args:
        df (pd.DataFrame): DataFrame with temperature data
        threshold (float): Z-score threshold (default: 3.0 = 99.7% confidence)
    
    Returns:
        pd.DataFrame: DataFrame with anomaly indicators
    
    Example:
        >>> anomalies = detect_anomalies(df)
        >>> print(anomalies[anomalies["is_anomaly"]])
    """
    
    df_copy = df.copy()
    
    # Calculate z-scores
    mean_temp = df["temperature_avg"].mean()
    std_temp = df["temperature_avg"].std()
    
    df_copy["z_score"] = (df["temperature_avg"] - mean_temp) / std_temp
    df_copy["is_anomaly"] = abs(df_copy["z_score"]) > threshold
    
    return df_copy


def calculate_trend(df: pd.DataFrame) -> Dict[str, float]:
    """
    Calculate temperature trend over the year (warming/cooling rate).
    
    Args:
        df (pd.DataFrame): DataFrame with 'temperature_avg' column and date index
    
    Returns:
        dict: Trend analysis with:
            - slope: Temperature change per month (°C/month)
            - trend_direction: "warming", "cooling", or "stable"
            - r_squared: Goodness of fit (0-1)
    
    Example:
        >>> trend = calculate_trend(df)
        >>> print(f"Trend: {trend['trend_direction']} at {trend['slope']:.3f}°C/month")
    """
    
    # Convert index to numeric (days since start)
    x = np.arange(len(df))
    y = df["temperature_avg"].values
    
    # Fit linear regression
    coefficients = np.polyfit(x, y, 1)
    slope = coefficients[0]
    intercept = coefficients[1]
    
    # Calculate R-squared
    y_pred = slope * x + intercept
    ss_res = np.sum((y - y_pred) ** 2)
    ss_tot = np.sum((y - np.mean(y)) ** 2)
    r_squared = 1 - (ss_res / ss_tot)
    
    # Determine trend direction
    if abs(slope) < 0.001:
        trend_direction = "stable"
    elif slope > 0:
        trend_direction = "warming"
    else:
        trend_direction = "cooling"
    
    # Convert slope to per-month rate (approximately 30 days)
    slope_per_month = slope * 30
    
    return {
        "slope": slope_per_month,
        "trend_direction": trend_direction,
        "r_squared": r_squared
    }


def clean_data(df: pd.DataFrame, method: str = "interpolate") -> pd.DataFrame:
    """
    Clean temperature data by handling missing values.
    
    Args:
        df (pd.DataFrame): DataFrame with temperature data
        method (str): Method to handle missing values:
            - 'interpolate': Linear interpolation
            - 'forward_fill': Forward fill
            - 'drop': Remove rows with NaN
    
    Returns:
        pd.DataFrame: Cleaned DataFrame
    
    Example:
        >>> df_clean = clean_data(df)
    """
    
    df_copy = df.copy()
    
    if method == "interpolate":
        df_copy = df_copy.interpolate(method="linear")
    elif method == "forward_fill":
        df_copy = df_copy.fillna(method="ffill")
    elif method == "drop":
        df_copy = df_copy.dropna()
    
    return df_copy


def merge_location_data(df_a: pd.DataFrame, df_b: pd.DataFrame) -> pd.DataFrame:
    """
    Merge two single-location DataFrames on date.

    Columns are suffixed with _a / _b (e.g. temperature_avg_a). Only dates
    present in both DataFrames are kept.
    """
    return df_a.add_suffix("_a").join(df_b.add_suffix("_b"), how="inner")


def calculate_comparison_metrics(merged_df: pd.DataFrame, windows: list = [7, 30]) -> pd.DataFrame:
    """
    Add the daily difference (B - A) and moving averages for both locations.
    """
    df = merged_df.copy()
    df["difference"] = df["temperature_avg_b"] - df["temperature_avg_a"]
    for w in windows:
        for loc in ("a", "b"):
            df[f"ma_{w}_{loc}"] = df[f"temperature_avg_{loc}"].rolling(w, center=True, min_periods=1).mean()
        df[f"difference_ma_{w}"] = df["difference"].rolling(w, center=True, min_periods=1).mean()
    return df


def get_location_statistics(df: pd.DataFrame, location_name: str) -> Dict[str, float]:
    """
    Summary statistics for one location (single-location DataFrame with
    temperature_avg / temperature_min / temperature_max columns).
    """
    avg = df["temperature_avg"]
    x = np.arange(len(avg))
    slope_per_day = np.polyfit(x, avg.values, 1)[0]
    return {
        "location": location_name,
        "mean_temp_c": avg.mean(),
        "median_temp_c": avg.median(),
        "std_dev_c": avg.std(),
        "coef_variation_pct": avg.std() / abs(avg.mean()) * 100 if avg.mean() else np.nan,
        "warmest_day": avg.idxmax().date(),
        "warmest_day_c": avg.max(),
        "coldest_day": avg.idxmin().date(),
        "coldest_day_c": avg.min(),
        "record_high_c": df["temperature_max"].max(),
        "record_low_c": df["temperature_min"].min(),
        "trend_c_per_month": slope_per_day * 30,
    }
