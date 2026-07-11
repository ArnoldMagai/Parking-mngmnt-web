import pandas as pd
import os

# -----------------------------
# PATHS
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_PATH = os.path.join(
    BASE_DIR,
    "dataset",
    "clean_parking_data.csv"
)

df = pd.read_csv(DATA_PATH)

print("="*60)
print("BIRMINGHAM PARKING DATASET ANALYSIS")
print("="*60)

print("\nDataset Shape")
print(df.shape)

print("\n")

# ----------------------------------
# NUMBER OF PARKING FACILITIES
# ----------------------------------
print("Number of Parking Facilities")

print(df["SystemCodeNumber"].nunique())

print("\n")

# ----------------------------------
# FACILITY WITH MOST RECORDS
# ----------------------------------

print("Top 10 Facilities")

print(
    df["SystemCodeNumber"]
    .value_counts()
    .head(10)
)

print("\n")

# ----------------------------------
# AVERAGE OCCUPANCY
# ----------------------------------

print("Average Occupancy")

print(df["Occupancy"].mean())

print("\n")

# ----------------------------------
# BUSIEST HOUR
# ----------------------------------

print("Average Occupancy Per Hour")

hourly = df.groupby("hour")["Occupancy"].mean()

print(hourly)

print("\n")

# ----------------------------------
# BUSIEST DAY
# ----------------------------------

days = {
0:"Monday",
1:"Tuesday",
2:"Wednesday",
3:"Thursday",
4:"Friday",
5:"Saturday",
6:"Sunday"
}

daily = df.groupby("day")["Occupancy"].mean()

daily.index = daily.index.map(days)

print("Average Occupancy Per Day")

print(daily)

print("\n")

# ----------------------------------
# CAPACITY UTILIZATION
# ----------------------------------

print("Average Utilization (%)")

print(df["occupancy_percentage"].mean())

print("\n")

print("="*60)
print("EDA COMPLETE")
print("="*60)