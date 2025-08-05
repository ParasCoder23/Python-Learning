import pandas as pd
import numpy as np

# Generate a date range for a month
dates = pd.date_range(start='2025-04-01', periods=31, freq='D')

# Generate sample values
np.random.seed(42)  # Makes data consistent every time you run it
temperature = np.random.uniform(10, 35, size=len(dates))     # °C
humidity = np.random.uniform(40, 90, size=len(dates))        # %
wind_speed = np.random.uniform(5, 20, size=len(dates))       # km/h
pressure = np.random.uniform(990, 1020, size=len(dates))     # hPa

# Create the DataFrame
weather_df = pd.DataFrame({
    'Date': dates,
    'Mean temperature': np.round(temperature, 1),
    'Humidity': np.round(humidity, 1),
    'Wind speed': np.round(wind_speed, 1),
    'Mean pressure': np.round(pressure, 1)
})

# Save as CSV
weather_df.to_csv('weather_data.csv', index=False)
print("✅ File 'weather_data.csv' has been generated!")