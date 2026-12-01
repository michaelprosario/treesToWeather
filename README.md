# Annual Temperature Trend Analysis 🌡️

Analyze temperature patterns for any location on Earth over the past year using real weather data!

## Overview

This project provides a **beginner-friendly Python application** that:
- 📊 Fetches historical temperature data from free weather APIs
- 📈 Visualizes annual temperature trends with interactive graphs
- 📉 Calculates statistics and trend analysis
- 📚 Teaches Python basics along the way

**Perfect for:** Students, data enthusiasts, and Python beginners!

---

## 🚀 Quick Start

### 1. Installation

**Prerequisites:**
- Python 3.8 or higher
- pip (Python package manager)

**Clone the repository:**
```bash
cd treesToWeather
```

**Install dependencies:**
```bash
pip install -r requirements.txt
```

### 2. Run the Jupyter Notebook

```bash
jupyter notebook temperature_analysis.ipynb
```

This opens an interactive notebook in your web browser. Follow the step-by-step instructions to analyze any location!

### 3. Quick Example

```python
from src.fetch_weather_data import fetch_annual_temperature
from src.data_processing import get_statistics
from src.visualize_trends import plot_temperature_trend_plotly

# Fetch data for San Francisco
df = fetch_annual_temperature(37.7749, -122.4194, year=2024)

# Get statistics
stats = get_statistics(df)
print(f"Average temperature: {stats['annual_avg']:.1f}°C")

# Create interactive graph
fig = plot_temperature_trend_plotly(df)
fig.show()
```

---

## 📚 For Python Beginners

### What is Python?

Python is a **programming language** - a way to give instructions to computers. It's known for being:
- **Easy to read**: Code looks similar to English
- **Powerful**: Used by companies like Google, Netflix, and NASA
- **Versatile**: Used for data analysis, web development, AI, and more

**Example Python code:**
```python
name = "Alice"
age = 25
print(f"Hello, {name}! You are {age} years old.")
```

### Understanding This Project

#### Basic Concepts Used

**1. Variables**
```python
latitude = 37.7749     # Store a number in a variable
print(latitude)        # Use the variable later
```

**2. Functions**
```python
def say_hello(name):   # Define a function that takes one input
    return f"Hello, {name}!"

result = say_hello("Alice")  # Call the function
print(result)
```

**3. Libraries (Packages)**
Libraries are pre-written code that others have created:
```python
import pandas      # Library for working with data
df = pandas.DataFrame()  # Use something from the library
```

**4. Data Frames**
A DataFrame is like a spreadsheet in Python:
```python
# Has rows and columns, just like Excel
# Rows = different dates
# Columns = temperature, humidity, etc.
print(df.head())   # Show first 5 rows
```

### How Our Project Works

```
1. USER INPUTS LOCATION
   ↓
2. FETCH DATA FROM API
   "Give me temperature data for this location"
   ↓
3. PROCESS DATA
   "Calculate moving averages, statistics"
   ↓
4. VISUALIZE RESULTS
   "Create beautiful graphs"
   ↓
5. DISPLAY TO USER
```

---

## 📖 Notebook Walkthrough

### What's in `temperature_analysis.ipynb`?

The notebook is divided into 11 easy steps:

#### **Step 1-2: Setup**
- Import libraries (telling Python what tools we need)
- Configure your location coordinates

#### **Step 3: Fetch Data**
- Download real temperature data from Open-Meteo API
- No API key needed!

#### **Step 4: Quality Check**
- Make sure the data looks good
- Check for missing values

#### **Step 5: Calculate Trends**
- Create moving averages (smooth out daily noise)
- See the bigger picture

#### **Step 6-7: Statistics & Graphs**
- Annual statistics (average, min, max temperatures)
- Interactive graphs you can zoom and explore

#### **Step 8-10: Deep Dive Analysis**
- Monthly breakdown
- Heatmaps showing seasonal patterns
- Summary statistics

#### **Step 11: Save Results**
- Export data as CSV
- Save statistics as text file

---

## 🌍 Finding Coordinates

### Method 1: Google Maps (Easiest)
1. Open [Google Maps](https://maps.google.com)
2. Right-click on a location
3. The coordinates appear at the top

**Example:** San Francisco
- Look at the coordinates: `37.7749, -122.4194`
- **37.7749** = Latitude (North/South position)
- **-122.4194** = Longitude (East/West position, negative = West)

### Method 2: GPS Format
If you have GPS coordinates:
- N 51.5074° = 51.5074 (positive for North)
- S 33.8688° = -33.8688 (negative for South)
- E 139.6503° = 139.6503 (positive for East)
- W 122.4194° = -122.4194 (negative for West)

### Common Locations

| City | Latitude | Longitude |
|------|----------|-----------|
| San Francisco, CA | 37.7749 | -122.4194 |
| New York City, NY | 40.7128 | -74.0060 |
| London, UK | 51.5074 | -0.1278 |
| Tokyo, Japan | 35.6762 | 139.6503 |
| Sydney, Australia | -33.8688 | 151.2093 |
| Dubai, UAE | 25.2048 | 55.2708 |
| São Paulo, Brazil | -23.5505 | -46.6333 |

---

## 📊 Understanding the Graphs

### Main Temperature Trend Line

The interactive graph shows:

**Lines and Areas:**
- **Blue line** = Daily average temperature
- **Blue shaded area** = The range between daily low and high
- **Orange dashed line** = 7-day moving average (short-term trend)
- **Red dashed line** = 30-day moving average (long-term trend)

**Why moving averages?**
Imagine a mountain road with bumps. If you're just looking at the bumps, you can't see if you're going up or down overall. Moving averages are like smoothing out the road so you can see the actual slope.

### How to Interact

1. **Hover** = See exact temperature at any point
2. **Zoom** = Click and drag to zoom into a time period
3. **Pan** = Hold Shift and drag to move around
4. **Reset** = Click the camera/home icon to reset view
5. **Download** = Click the camera icon to save as PNG

---

## 🔧 Project Structure

```
treesToWeather/
├── temperature_analysis.ipynb    # Main Jupyter notebook
├── README.md                     # This file
├── techPlan.md                   # Technical documentation
├── requirements.txt              # Python dependencies
├── src/                          # Python modules
│   ├── __init__.py
│   ├── fetch_weather_data.py    # Fetch from API
│   ├── data_processing.py       # Process and analyze
│   └── visualize_trends.py      # Create graphs
└── data/                         # Output files (created when you run)
    └── temperature_data_*.csv   # Exported data
```

---

## 🎯 Glossary - Terms Explained

| Term | Explanation |
|------|-------------|
| **API** | A way for programs to talk to each other. Like ordering from a restaurant - you ask, the waiter brings the answer. |
| **DataFrame** | A table in Python. Rows are observations (dates), columns are variables (temperature, humidity). |
| **Moving Average** | A smoothed version of data. Take 7 days of temperatures, average them, move forward one day, repeat. |
| **Library** | Pre-written code that someone else created. Like a cookbook of recipes you can use. |
| **Dataset** | A collection of data about something. Our dataset = temperature readings for one year. |
| **Latitude** | Your position North (positive) or South (negative) of the equator. |
| **Longitude** | Your position East (positive) or West (negative) of the Prime Meridian. |
| **Trend** | The general direction data is moving. Up = warming, Down = cooling. |
| **Statistics** | Numbers that describe data. Like average, minimum, maximum. |

---

## 🛠️ Using the Python Modules Directly

If you want to use the Python code in your own scripts:

### Example 1: Simple Analysis

```python
from src.fetch_weather_data import fetch_annual_temperature
from src.data_processing import get_statistics

# Get data for New York in 2024
df = fetch_annual_temperature(40.7128, -74.0060, year=2024)

# Calculate statistics
stats = get_statistics(df)

# Print results
print(f"Warmest: {stats['annual_max']:.1f}°C")
print(f"Coldest: {stats['annual_min']:.1f}°C")
print(f"Average: {stats['annual_avg']:.1f}°C")
```

### Example 2: Multiple Locations

```python
locations = {
    "San Francisco": (37.7749, -122.4194),
    "New York": (40.7128, -74.0060),
    "London": (51.5074, -0.1278)
}

for city, (lat, lon) in locations.items():
    df = fetch_annual_temperature(lat, lon, year=2024)
    stats = get_statistics(df)
    print(f"{city}: {stats['annual_avg']:.1f}°C average")
```

### Example 3: Custom Analysis

```python
from src.fetch_weather_data import fetch_annual_temperature
from src.data_processing import calculate_moving_averages, calculate_trend
from src.visualize_trends import plot_temperature_trend_plotly

df = fetch_annual_temperature(37.7749, -122.4194, year=2024)
df = calculate_moving_averages(df)

trend = calculate_trend(df)
print(f"Trend: {trend['trend_direction']} at {trend['slope']:.4f}°C/month")

fig = plot_temperature_trend_plotly(df)
fig.show()
```

---

## 🐛 Troubleshooting

### "ModuleNotFoundError: No module named 'pandas'"

**Problem:** Python can't find required packages.

**Solution:**
```bash
pip install -r requirements.txt
```

### "Could not connect to API"

**Problem:** Network issue or API is down.

**Solution:**
1. Check your internet connection
2. Try again in a few moments
3. Check if Open-Meteo is up: https://open-meteo.com/

### "Invalid coordinates"

**Problem:** Latitude or longitude is out of range.

**Solution:**
- Latitude must be between -90 and 90
- Longitude must be between -180 and 180
- Double-check your coordinates on Google Maps

### Notebook doesn't run

**Problem:** Jupyter isn't installed or won't start.

**Solution:**
```bash
pip install jupyter
jupyter notebook temperature_analysis.ipynb
```

---

## 📚 Learning Resources

### Python Basics
- **[Python Official Tutorial](https://docs.python.org/3/tutorial/)** - Official Python guide
- **[Real Python for Beginners](https://realpython.com/)** - Excellent tutorials
- **[Codecademy Python Course](https://www.codecademy.com/learn/learn-python-3)** - Interactive learning

### Data Analysis
- **[Pandas Documentation](https://pandas.pydata.org/docs/)** - DataFrame guide
- **[NumPy Guide](https://numpy.org/doc/)** - Numerical computing

### Visualization
- **[Matplotlib Tutorial](https://matplotlib.org/stable/tutorials/index.html)** - Static plots
- **[Plotly Guide](https://plotly.com/python/)** - Interactive plots

### Weather Data
- **[Open-Meteo API Docs](https://open-meteo.com/)** - Our data source
- **[Weather API Formats](https://en.wikipedia.org/wiki/JSON)** - Understanding JSON data

---

## 🤝 Contributing

Found a bug or have an idea? Contributions welcome!

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

---

## 📄 License

This project is open source and available under the MIT License.

---

## 🎓 Educational Value

This project teaches:
- ✅ Python programming fundamentals
- ✅ Working with APIs and real-world data
- ✅ Data processing and analysis (pandas, numpy)
- ✅ Data visualization (matplotlib, plotly)
- ✅ Time-series analysis
- ✅ Statistical thinking
- ✅ Code organization and best practices

**Perfect for:**
- 🎓 Computer Science students
- 📊 Data Science beginners
- 🌍 Environmental science students
- 💻 Anyone learning to code
- 🔬 Science project inspiration

---

## 📞 Support

Having trouble? 

1. **Check the [Troubleshooting section](#-troubleshooting)** above
2. **Read the [Glossary](#-glossary---terms-explained)** for term definitions
3. **Review the [notebook walkthrough](#-notebook-walkthrough)** for step-by-step help
4. **Check the [techPlan.md](techPlan.md)** for technical details

---

## 🌟 Fun Ideas to Extend This Project

1. **Compare multiple years** - See how temperatures changed over time
2. **Analyze your favorite cities** - Compare climate in different locations
3. **Create a web app** - Use Flask or Streamlit to make it interactive
4. **Add humidity data** - Extend the API calls to include more weather variables
5. **Build a database** - Store historical data and track changes over years
6. **Create alerts** - Notify when unusual temperatures occur
7. **Publish findings** - Write a blog post about your analysis

---

## 🎉 You're All Set!

You now have everything you need to analyze temperature data for any location! 

**Next steps:**
1. Open the Jupyter notebook
2. Change the coordinates to your favorite location
3. Run each cell and see the results
4. Experiment and explore!

**Happy data analyzing!** 🌍📊🔬

---

**Last Updated:** December 1, 2024  
**Version:** 1.0.0  
**Maintainer:** Copilot