# Technical Plan: Comparative Temperature Trends Analysis

## 1. Requirement Summary
Build a Jupyter notebook that:
- Retrieves average daily temperature for two specific locations over one year
- Compares temperature trends between the locations
- Displays side-by-side visualizations for easy comparison
- Provides statistical analysis of temperature differences
- Identifies patterns, anomalies, and seasonal variations

---

## 2. Locations Specified

### Location A
- Latitude: 28.827148460966676
- Longitude: -81.31504778671528

### Location B
- Latitude: 28.82614550873511
- Longitude: -81.31883762376361

**Note:** The locations are ~0.39 km apart in central Florida. Open-Meteo's historical data comes from reanalysis models (ERA5-Land, ~9 km grid), which return one value per grid cell, so **both points are expected to return identical data** (correlation = 1.0, difference = 0). The notebook detects this case and explains it. To see real differences, use points >10-20 km apart.

---

## 3. Architecture Overview

```
User Request (Two Locations)
    ↓
Weather API - Location A (fetch historical data)
    ↓
Weather API - Location B (fetch historical data)
    ↓
Data Processing (pandas - normalize and aggregate)
    ↓
Comparative Analysis (differences, correlations, trends)
    ↓
Side-by-Side Visualizations (matplotlib/plotly)
    ↓
Jupyter Notebook Output with Insights
```

---

## 4. Technology Stack

### Core Libraries
| Component | Library | Reason |
|-----------|---------|--------|
| Data Processing | `pandas` | Efficient time-series data manipulation and multi-location aggregation |
| Visualization | `matplotlib` + `plotly` | Static plots + interactive trends for comparison |
| API Requests | `requests` | Simple HTTP requests to weather APIs |
| Numerical Ops | `numpy` | Statistical calculations and array operations |
| Statistics | `scipy` | Correlation, regression, and statistical tests |
| Notebook | `jupyter` | Interactive environment for exploration |

### Weather Data Source
**Primary: Open-Meteo API**
- ✅ Free historical weather data (1940-present)
- ✅ No API key required
- ✅ Supports any latitude/longitude globally
- ✅ Returns daily aggregates (min, max, average temperature)
- Endpoint: `https://archive-api.open-meteo.com/v1/archive`

---

## 5. Implementation Plan

### Phase 1: Data Retrieval for Both Locations
**File: `fetch_weather_data.py`**
```python
Function: fetch_annual_temperature(latitude, longitude, year)
  Input:
    - latitude (float): Location latitude
    - longitude (float): Location longitude
    - year (int): Target year (default: last year)
  
  Output:
    - pandas DataFrame with columns:
      * date (YYYY-MM-DD)
      * temperature_avg (°C)
      * temperature_min (°C)
      * temperature_max (°C)
  
  Steps:
    1. Calculate date range (Jan 1 - Dec 31 of target year)
    2. Call Open-Meteo API
    3. Parse JSON response
    4. Create DataFrame
    5. Convert to appropriate data types

Function: fetch_both_locations(lat_a, long_a, lat_b, long_b, year)
  - Fetches data for both locations
  - Returns dictionary with keys: 'location_a', 'location_b'
  - Each contains a DataFrame
```

### Phase 2: Data Processing & Normalization
**File: `data_processing.py`**
```python
Function: merge_location_data(df_a, df_b)
  - Merge DataFrames on date
  - Rename columns: temperature_avg_a, temperature_avg_b, etc.
  - Handle missing data
  - Return single merged DataFrame

Function: calculate_comparison_metrics(merged_df)
  - Temperature difference (location_b - location_a)
  - Daily difference statistics
  - Calculate 7-day and 30-day moving averages for both
  
Function: get_location_statistics(df, location_name)
  - Annual average temperature
  - Warmest/coldest days
  - Trend slope (warming/cooling rate)
  - Standard deviation
  - Min/Max range
  - Coefficient of variation
```

### Phase 3: Comparative Analysis
**File: `analysis.py`**
```python
Function: correlation_analysis(merged_df)
  - Pearson correlation between locations
  - Lag correlation (do temperature changes follow each other?)
  - Regression analysis
  
Function: difference_analysis(merged_df)
  - Mean absolute difference
  - Maximum differences (days when most divergent)
  - Monthly difference patterns
  
Function: seasonal_analysis(merged_df)
  - Temperature by season (spring, summer, fall, winter)
  - Seasonal variation comparison
  - Hottest/coldest months for each location
```

### Phase 4: Visualization
**File: `compare_visualizations.py`** (separate from the single-location `visualize_trends.py`)
```python
Function: plot_comparison_overlay(merged_df)
  - Single plot with both temperature lines
  - Different colors for each location
  - Interactive legend
  
Function: plot_side_by_side(merged_df)
  - Two subplots (location A vs location B)
  - Identical scales for comparison
  - Matching time axes
  
Function: plot_difference_trend(merged_df)
  - Temperature difference over time
  - Positive/negative coloring
  - Moving average trend line
  
Function: plot_distribution_comparison(merged_df)
  - Histograms of daily temperatures
  - Box plots for seasonal breakdown
  - Violin plots for distribution shape
  
Function: plot_correlation_matrix(merged_df)
  - Heatmap showing correlation
  - Scatter plot with regression line
  
Function: plot_monthly_comparison(merged_df)
  - Bar chart: average monthly temperatures
  - Side-by-side comparison per month
```

### Phase 5: Jupyter Notebook Structure
**File: `temperature_comparison.ipynb`**

```
Cell 1: Setup & Imports
  - Load libraries
  - Set styling and plot configuration
  
Cell 2: Configuration
  - Define location coordinates and names
  - Define year range
  - Define parameters for analysis
  
Cell 3: Fetch Weather Data
  - Call fetch_both_locations()
  - Display data preview
  - Check data completeness
  
Cell 4: Data Integration & Validation
  - Merge datasets
  - Validate no missing values
  - Display merged data summary
  
Cell 5: Location Statistics Comparison
  - Calculate statistics for both locations
  - Create comparison table
  - Display key metrics
  
Cell 6: Visualization - Temperature Trends
  - Plot overlay (both on same axes)
  - Plot side-by-side subplots
  
Cell 7: Visualization - Difference Analysis
  - Plot temperature difference over time
  - Identify when locations differ most
  
Cell 8: Correlation & Relationship Analysis
  - Calculate correlation coefficient
  - Scatter plot with regression
  - Interpret relationship
  
Cell 9: Seasonal Analysis
  - Break down by season
  - Create seasonal comparison plots
  - Seasonal statistics table
  
Cell 10: Monthly Deep Dive
  - Monthly average comparison
  - Monthly patterns
  - Identify warmest/coldest months
  
Cell 11: Distribution Analysis
  - Histograms and box plots
  - Statistical distribution comparison
  
Cell 12: Key Insights & Summary
  - Text summary of findings
  - Bullet points of main observations
  - Climate characteristics
  
Cell 13: Export Results (Optional)
  - Save comparison data to CSV
  - Save visualizations as PNG
  - Generate summary report
```

---

## 6. Data Flow Example

**Input:**
```
Location A: 28.827148460966676, -81.31504778671528
Location B: 28.82614550873511, -81.31883762376361
Year: 2024 (or most recent full year)
```

**Processing:**
1. API Request Location A: Fetch 365 daily records
2. API Request Location B: Fetch 365 daily records
3. Merge on date: Create single DataFrame
4. Calculate differences: LocationB_temp - LocationA_temp
5. Calculate statistics:
   - Correlation: 1.0 (verified for 2025: both points fall in the same ~9 km grid cell)
   - Mean difference: 0.0°C
   - Standard deviation of difference: 0.0°C

**Output:**
- Overlay plot showing both temperature trends
- Difference plot showing temperature deviation
- Statistical summary table
- Correlation analysis
- Seasonal breakdown
- Key insights about climate differences

---

## 7. File Structure

```
treesToWeather/
├── techPlan2.md                       # This document
├── temperature_comparison.ipynb       # Main comparative analysis notebook
├── src/
│   ├── __init__.py
│   ├── fetch_weather_data.py         # Dual-location API calls
│   ├── data_processing.py            # Merge and normalize data
│   ├── analysis.py                   # Comparative analysis (new)
│   ├── visualize_trends.py           # Single-location plots (existing)
│   └── compare_visualizations.py     # Comparative plots (new)
├── data/
│   └── temperature_comparison.csv    # Cached comparison results
└── requirements.txt                  # Python dependencies
```

---

## 8. Dependencies

```text
# requirements.txt
jupyter>=1.0.0
pandas>=2.0.0
numpy>=1.24.0
matplotlib>=3.7.0
plotly>=5.14.0
requests>=2.31.0
scipy>=1.10.0
python-dateutil>=2.8.2
```

---

## 9. Key Analytical Questions Addressed

1. **Are the locations similar in temperature?**
   - Correlation coefficient
   - Mean temperature difference
   
2. **When do they differ most?**
   - Days with maximum differences
   - Seasonal patterns
   
3. **What are the climate characteristics of each location?**
   - Annual averages
   - Temperature ranges
   - Variability metrics
   
4. **Are there lagged effects?**
   - Does one location's temperature trend lead the other?
   - Cross-correlation analysis
   
5. **How do seasons compare?**
   - Summer/winter differences between locations
   - Spring/fall characteristics
   
6. **What is the statistical relationship?**
   - Regression analysis
   - Prediction capability
   - Strength of relationship

---

## 10. Expected Outcomes

After running the notebook, users will see:

1. **📊 Comparative Trend Graphs**
   - Overlay plot showing both locations
   - Side-by-side subplots for direct comparison
   
2. **📈 Difference Analysis**
   - How much one location is warmer/cooler than the other
   - Temporal patterns in differences
   
3. **📋 Statistical Comparison Table**
   - Annual averages
   - Min/max temperatures
   - Standard deviation
   - Ranges and variations
   
4. **🔗 Correlation Analysis**
   - Relationship strength (correlation coefficient)
   - Scatter plot with best-fit line
   - Predictability metrics
   
5. **🌡️ Seasonal Breakdown**
   - How seasonal patterns differ
   - Which season shows biggest difference
   
6. **💡 Key Insights**
   - Text interpretation of findings
   - Climate characteristics
   - Practical observations

---

## 11. Success Criteria

- [ ] Notebook runs without errors for specified locations
- [ ] Data fetched for full year (365+ days) for both locations
- [ ] Temperature values align with known climate data
- [ ] All visualization types render correctly
- [ ] Correlation coefficient calculated and interpreted
- [ ] Comparative statistics are accurate
- [ ] Text explanations aid understanding of climate differences
- [ ] Notebook handles edge cases (missing data, API failures)
- [ ] Code is well-commented and clear
- [ ] Documentation explains all analysis sections

---

## 12. Data Validation

### Expected Results for Florida Locations
- **Annual Average**: ~22°C (2025 result: 21.7°C)
- **Summer High**: ~32-34°C (June-August)
- **Winter Low**: ~12-16°C (December-February)
- **Difference between locations**: <1°C on most days
- **Correlation**: 1.0 when both points share a grid cell (<~9 km apart); 0.95+ for farther points

---

## 13. Implementation Timeline

| Phase | Duration | Deliverable |
|-------|----------|-------------|
| 1. Data Retrieval | 1-2 hours | Working API calls, data validation |
| 2. Data Processing | 1 hour | Merged DataFrame, error handling |
| 3. Analysis Functions | 1-2 hours | Comparative metrics and statistics |
| 4. Visualizations | 2 hours | All 6+ plot types working |
| 5. Notebook Assembly | 1 hour | Integrated notebook with explanations |
| 6. Testing & Validation | 1 hour | Verification with known data |
| 7. Documentation | 1 hour | README and inline comments |

**Total Estimated Time: 8-10 hours**

---

## 14. Future Enhancements

- 📅 Multi-year comparison (trends over time)
- 📍 Add more locations for regional climate analysis
- 🗺️ Interactive map showing location coordinates
- 📊 Add precipitation, humidity, wind data
- 🤖 Machine learning: predict one location from the other
- 📱 Deploy as web app for broader accessibility
- 💾 Database storage for cached results
- 📧 Automated email reports with climate insights

---

## 15. References & Resources

- **Open-Meteo API**: https://open-meteo.com/en/docs/historical-weather-api
- **Pandas Documentation**: https://pandas.pydata.org/docs/
- **SciPy Statistics**: https://docs.scipy.org/doc/scipy/reference/stats.html
- **Plotly Express**: https://plotly.com/python/plotly-express/
- **Matplotlib Subplots**: https://matplotlib.org/stable/tutorials/subplots_axes_and_figures.html

---

**Document Version**: 1.0  
**Created**: 2026-12-01  
**Status**: Implemented ✓ (`temperature_comparison.ipynb`, executed with 2025 data)  
**Authors**: Copilot, Michael Prosario
