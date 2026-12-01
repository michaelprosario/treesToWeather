"""
Fetch historical temperature data from Open-Meteo API.

This module provides functions to retrieve daily average, minimum, and maximum
temperatures for any location using latitude and longitude coordinates.
"""

import time

import requests
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, Tuple, Optional


def fetch_annual_temperature(
    latitude: float,
    longitude: float,
    year: Optional[int] = None,
    timezone: str = "UTC"
) -> pd.DataFrame:
    """
    Fetch annual temperature data from Open-Meteo API.
    
    Args:
        latitude (float): Location latitude (-90 to 90)
        longitude (float): Location longitude (-180 to 180)
        year (int, optional): Target year. Defaults to current year.
        timezone (str): Timezone for the location. Defaults to "UTC"
    
    Returns:
        pd.DataFrame: DataFrame with columns:
            - date: Date (YYYY-MM-DD)
            - temperature_avg: Average temperature (°C)
            - temperature_min: Minimum temperature (°C)
            - temperature_max: Maximum temperature (°C)
    
    Raises:
        ValueError: If coordinates are out of valid range
        requests.RequestException: If API call fails
    
    Example:
        >>> df = fetch_annual_temperature(37.7749, -122.4194, 2024)
        >>> print(df.head())
    """
    
    # Validate coordinates
    if not (-90 <= latitude <= 90):
        raise ValueError(f"Latitude must be between -90 and 90, got {latitude}")
    if not (-180 <= longitude <= 180):
        raise ValueError(f"Longitude must be between -180 and 180, got {longitude}")
    
    # Set year to current year if not provided
    if year is None:
        year = datetime.now().year
    
    # Define date range
    start_date = f"{year}-01-01"
    end_date = f"{year}-12-31"
    
    # Open-Meteo API endpoint
    base_url = "https://archive-api.open-meteo.com/v1/archive"
    
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": start_date,
        "end_date": end_date,
        "daily": "temperature_2m_max,temperature_2m_min,temperature_2m_mean",
        "timezone": timezone,
        "temperature_unit": "celsius"
    }
    
    max_attempts = 3
    for attempt in range(1, max_attempts + 1):
        try:
            response = requests.get(base_url, params=params, timeout=30)
            response.raise_for_status()  # Raise exception for bad status codes
            break
        except requests.RequestException as e:
            if attempt == max_attempts:
                raise requests.RequestException(f"Failed to fetch data from API: {e}")
            time.sleep(2 * attempt)
    
    data = response.json()
    
    # Check if request was successful
    if "daily" not in data:
        raise ValueError("Invalid response from API. Check coordinates and try again.")
    
    daily_data = data["daily"]
    
    # Create DataFrame
    df = pd.DataFrame({
        "date": pd.to_datetime(daily_data["time"]),
        "temperature_max": daily_data["temperature_2m_max"],
        "temperature_min": daily_data["temperature_2m_min"],
        "temperature_avg": daily_data["temperature_2m_mean"]
    })
    
    # Set date as index for easier time-series operations
    df.set_index("date", inplace=True)
    
    return df


def fetch_both_locations(
    location_a: Tuple[float, float],
    location_b: Tuple[float, float],
    year: Optional[int] = None,
    timezone: str = "UTC",
) -> Dict[str, pd.DataFrame]:
    """
    Fetch annual temperature data for two (latitude, longitude) locations.

    Returns:
        dict: {"location_a": DataFrame, "location_b": DataFrame}
    """
    return {
        "location_a": fetch_annual_temperature(*location_a, year=year, timezone=timezone),
        "location_b": fetch_annual_temperature(*location_b, year=year, timezone=timezone),
    }


def get_location_info(latitude: float, longitude: float) -> dict:
    """
    Get location name from coordinates using reverse geocoding (optional).
    
    Args:
        latitude (float): Location latitude
        longitude (float): Location longitude
    
    Returns:
        dict: Location information with keys 'latitude', 'longitude'
        
    Note:
        In this implementation, we return a simple dict with coordinates.
        Can be extended to use a geocoding API for location names.
    """
    return {
        "latitude": latitude,
        "longitude": longitude,
        "coordinates": f"{latitude}, {longitude}"
    }
