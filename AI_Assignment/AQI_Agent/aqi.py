import pandas as pd

# Read dataset
df = pd.read_csv("city_day.csv")

# Select required columns (correct names)
df = df[["City", "Datetime", "PM2.5", "PM10", "NO2"]]

# Remove rows with missing values
df = df.dropna()

# Simple AQI calculation
def calculate_aqi(row):
    return max(row["PM2.5"] * 4, row["PM10"] * 2, row["NO2"])

df["Calculated_AQI"] = df.apply(calculate_aqi, axis=1)

# AQI Category
def aqi_category(aqi):
    if aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Satisfactory"
    elif aqi <= 200:
        return "Moderate"
    elif aqi <= 300:
        return "Poor"
    elif aqi <= 400:
        return "Very Poor"
    else:
        return "Severe"

df["AQI_Category"] = df["Calculated_AQI"].apply(aqi_category)

# Show output
print(df[["City", "Datetime", "Calculated_AQI", "AQI_Category"]].head())
