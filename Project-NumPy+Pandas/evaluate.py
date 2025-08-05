import pandas as pd
import matplotlib.pyplot as plt

# Replace with your actual file path
df = pd.read_csv('weather_data.csv')

# Preview the data

print(df)

# print(df.info())         # Data types and nulls
# print(df.describe())     # Summary stats
# print(df.columns)        # Column names


# Convert 'Date' column to datetime if needed
df['Date'] = pd.to_datetime(df['Date'])

# Plot temperature over time
plt.figure(figsize=(10,5))
plt.plot(df['Date'], df['Mean temperature'], color='orange')
plt.title('Daily Mean Temperature')
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.grid(True)
plt.show()

df['Month'] = df['Date'].dt.month
monthly_avg = df.groupby('Month')['Mean temperature'].mean()
print(monthly_avg)
