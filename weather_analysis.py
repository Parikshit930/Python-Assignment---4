# ------------------------------------
# Weather Data Visualizer Project
# ------------------------------------

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ------------------------------
# Task 1: Load the dataset
# ------------------------------
# Make sure weather.csv is in the same folder
df = pd.read_csv("weather.csv")
print("First 5 rows:")
print(df.head())
print("\nInfo:")
print(df.info())
print("\nDescribe:")
print(df.describe())

# ------------------------------
# IMPORTANT:
# Ye part depend karta hai tumhare CSV ke column names pe.
# Daily Delhi Climate dataset me normally columns hote hain:
# 'date', 'meantemp', 'humidity', 'wind_speed', 'meanpressure'
# Mai unhi ke hisaab se code likh raha hoon.
# ------------------------------

# ------------------------------
# Task 2: Data Cleaning
# ------------------------------
df.dropna(inplace=True)
df['date'] = pd.to_datetime(df['date'])

# Sirf relevant columns rakh rahe hain
df = df[['date', 'meantemp', 'humidity', 'wind_speed']]

# ------------------------------
# Task 3: Statistics with NumPy
# ------------------------------
daily_mean_temp = np.mean(df['meantemp'])
monthly_mean_temp = df.resample('M', on='date')['meantemp'].mean()
yearly_mean_temp = df.resample('Y', on='date')['meantemp'].mean()

print("\nDaily Mean Temperature:", daily_mean_temp)
print("\nMonthly Mean Temperature:")
print(monthly_mean_temp)
print("\nYearly Mean Temperature:")
print(yearly_mean_temp)

# ------------------------------
# Task 4: Visualizations
# ------------------------------

# 1) Daily temperature line chart
plt.figure()
plt.plot(df['date'], df['meantemp'])
plt.title("Daily Mean Temperature")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.savefig("daily_temperature.png")
plt.show()

# 2) Monthly average temperature bar chart
plt.figure()
monthly_mean_temp.plot(kind='bar')
plt.title("Monthly Average Temperature")
plt.xlabel("Month")
plt.ylabel("Temperature (°C)")
plt.savefig("monthly_avg_temp.png")
plt.show()

# 3) Scatter plot: humidity vs temperature
plt.figure()
plt.scatter(df['meantemp'], df['humidity'])
plt.title("Humidity vs Temperature")
plt.xlabel("Mean Temperature (°C)")
plt.ylabel("Humidity (%)")
plt.savefig("humidity_vs_temperature.png")
plt.show()

# 4) Combined figure: temp & humidity vs time
plt.figure()
plt.plot(df['date'], df['meantemp'], label='Mean Temp')
plt.plot(df['date'], df['humidity'], label='Humidity')
plt.title("Temperature and Humidity Over Time")
plt.xlabel("Date")
plt.ylabel("Value")
plt.legend()
plt.savefig("temp_and_humidity_together.png")
plt.show()

# ------------------------------
# Task 5: Grouping and Aggregation
# ------------------------------
monthly_stats = df.resample('M', on='date').agg({
    'meantemp': ['mean', 'min', 'max'],
    'humidity': ['mean'],
    'wind_speed': ['mean']
})

print("\nMonthly Aggregated Statistics:")
print(monthly_stats)

# ------------------------------
# Task 6: Export Cleaned Data
# ------------------------------
df.to_csv("weather_cleaned.csv", index=False)
print("\nCleaned weather data exported to weather_cleaned.csv")
