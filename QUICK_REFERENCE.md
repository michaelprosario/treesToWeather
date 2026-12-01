# Quick Reference Guide 📋

## 🚀 Getting Started (60 seconds)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Launch notebook
jupyter notebook temperature_analysis.ipynb

# 3. In the notebook:
#    - Change coordinates in Step 2
#    - Press Shift+Enter to run each cell
#    - Interact with the graphs!
```

---

## 📂 File Map

| File | Purpose | Size |
|------|---------|------|
| `temperature_analysis.ipynb` | Interactive notebook (11 steps) | 16 KB |
| `README.md` | Complete guide + Python tutorial | 16 KB |
| `src/fetch_weather_data.py` | API integration | 3.7 KB |
| `src/data_processing.py` | Data analysis functions | 6.9 KB |
| `src/visualize_trends.py` | Plotting functions | 7.8 KB |
| `techPlan.md` | Technical architecture | 8 KB |
| `IMPLEMENTATION_SUMMARY.md` | What was built | 12 KB |
| `requirements.txt` | Dependencies | 116 B |

---

## 🎯 Key Functions

### Fetch Data
```python
from src.fetch_weather_data import fetch_annual_temperature

df = fetch_annual_temperature(37.7749, -122.4194, year=2024)
# Returns DataFrame with temperature_avg, temp_min, temp_max
```

### Analyze Data
```python
from src.data_processing import get_statistics, calculate_trend

stats = get_statistics(df)       # Annual statistics
trend = calculate_trend(df)      # Warming/cooling rate
```

### Visualize Data
```python
from src.visualize_trends import plot_temperature_trend_plotly

fig = plot_temperature_trend_plotly(df)
fig.show()
```

---

## 🌍 Popular Coordinates

Paste these into Step 2 of the notebook:

| Location | Latitude | Longitude |
|----------|----------|-----------|
| 🇺🇸 New York | 40.7128 | -74.0060 |
| 🇬🇧 London | 51.5074 | -0.1278 |
| 🇯🇵 Tokyo | 35.6762 | 139.6503 |
| 🇦🇺 Sydney | -33.8688 | 151.2093 |
| 🇨🇦 Toronto | 43.6532 | -79.3832 |
| 🇧🇷 Rio | -22.9068 | -43.1729 |

---

## 📊 Notebook Cells at a Glance

| Cell | Title | What It Does |
|------|-------|-------------|
| 1 | Introduction | Welcome & overview |
| 2 | Setup Imports | Load all Python libraries |
| 3 | Configuration | Set lat/long/year |
| 4 | Fetch Data | Download from API |
| 5 | Quality Check | Verify data is complete |
| 6 | Calculate Trends | Add moving averages |
| 7 | Statistics | Calculate annual stats |
| 8 | Interactive Graph | Main trend visualization |
| 9 | Monthly Breakdown | Month-by-month analysis |
| 10 | Statistics Summary | Print all metrics |
| 11 | Heatmap | Calendar visualization |
| 12 | Save Results | Export CSV files |
| 13 | Congratulations | Next steps & resources |

---

## 🛠️ Common Tasks

### Change Location
In Jupyter, Cell 3:
```python
latitude = 51.5074          # London example
longitude = -0.1278
```

### Analyze Different Year
In Jupyter, Cell 3:
```python
year = 2023                 # or any year from 1940-present
```

### Export Graphs as PNG
In interactive graph, click the camera icon in the top-right corner

### Save Data as CSV
Automatically saved in Jupyter Step 11, or manually:
```python
df.to_csv('my_data.csv')
```

---

## 📚 Documentation Hierarchy

```
👶 Beginner?
   → Start with README.md
   → Open temperature_analysis.ipynb
   → Follow the step-by-step guide

🤔 Technical details?
   → Read techPlan.md
   → Review src/*.py docstrings

🔧 Troubleshooting?
   → Check README.md Troubleshooting section
   → Review IMPLEMENTATION_SUMMARY.md

🚀 Ready to code?
   → Copy examples from Quick Reference
   → Extend the Python modules
```

---

## ✨ What You Can Do

| Goal | How |
|------|-----|
| Compare 2 cities | Run notebook twice with different coords |
| Analyze 5 years | Loop: `for year in [2020,2021,2022,2023,2024]` |
| Find coldest month | Look at monthly summary table |
| Detect anomalies | Use `detect_anomalies()` function |
| Export as image | Click camera icon on graph |
| Share results | Download CSV, attach to email |

---

## 🐛 Troubleshooting Quick Fixes

| Problem | Fix |
|---------|-----|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| API timeout | Try again (API down temporarily) |
| Invalid coordinates | Check lat (-90 to 90), lon (-180 to 180) |
| Notebook won't start | Run `pip install jupyter` |
| Graph not showing | Scroll down in notebook cell |
| "No such file" | Make sure you're in `treesToWeather/` directory |

---

## 💡 Tips & Tricks

1. **Hover on graphs** - See exact temperature values
2. **Zoom on graphs** - Click and drag to focus on time period
3. **Reset graph** - Click home icon to zoom back out
4. **Copy coordinates** - Right-click location on Google Maps
5. **Multiple runs** - Modify config and re-run cells
6. **Share notebook** - GitHub can display `.ipynb` files directly
7. **Learn Python** - Every cell has educational comments

---

## 📞 Need Help?

1. **Errors during import?** → Check requirements.txt installed
2. **Graph won't appear?** → Scroll down in cell, or check console
3. **API not working?** → Try different coordinates or year
4. **Don't understand code?** → Read README.md "For Python Beginners"
5. **Want to extend it?** → Study the src/*.py modules

---

## 🎓 Learning Path

```
Day 1: Run the notebook as-is with default location
Day 2: Change location to your hometown
Day 3: Analyze different years
Day 4: Read the Python basics in README.md
Day 5: Look at src/*.py to understand the code
Day 6: Modify the notebook to add your own analysis
Day 7: Create your own Python script using the functions
```

---

## 📦 Project at a Glance

```
✅ Ready to use: Yes
⚙️ Installation time: 2 minutes
⏱️ First analysis time: 30 seconds
📊 Data sources: Open-Meteo API (free, no key needed)
🎓 Learning time: 1 hour (notebook + README)
🔧 Setup difficulty: Beginner-friendly
```

---

**Last Updated:** December 1, 2024  
**Version:** 1.0.0
