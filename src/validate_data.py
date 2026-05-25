import pandas as pd
import os
import re

os.makedirs("output", exist_ok=True)

df = pd.read_csv("data/raw_bike_operations.csv")

duplicate_rows = df[df.duplicated(subset=["bike_id", "trip_date", "start_time", "end_time"], keep=False)]
duplicate_rows.to_csv("output/duplicate_records.csv", index=False)

missing_values = df[df[["bike_id", "trip_date", "start_time", "end_time", "operator_name"]].isnull().any(axis=1)]
missing_values.to_csv("output/missing_values.csv", index=False)

invalid_battery = df[
    (df["battery_used_percent"].notna()) &
    ((df["battery_used_percent"] < 0) | (df["battery_used_percent"] > 100))
]
invalid_battery.to_csv("output/invalid_battery.csv", index=False)

invalid_distance = df[
    (df["distance_km"].notna()) &
    ((df["distance_km"] < 0) | (df["distance_km"] > 100))
]
invalid_distance.to_csv("output/invalid_distance.csv", index=False)

def invalid_bikeid(x):
    if pd.isna(x):
        return False
    return not bool(re.fullmatch(r"EVB\d{3}", str(x)))

invalid_bike = df[df["bike_id"].apply(invalid_bikeid)]
invalid_bike.to_csv("output/invalid_bike_ids.csv", index=False)

def valid_date(x):
    try:
        pd.to_datetime(x, format="%Y-%m-%d")
        return True
    except:
        return False

invalid_dates = df[~df["trip_date"].apply(valid_date)]
invalid_dates.to_csv("output/invalid_dates.csv", index=False)

def invalid_time(row):
    try:
        start = pd.to_datetime(row["start_time"], format="%H:%M")
        end = pd.to_datetime(row["end_time"], format="%H:%M")
        return end <= start
    except:
        return True

invalid_timestamps = df[df.apply(invalid_time, axis=1)]
invalid_timestamps.to_csv("output/invalid_timestamps.csv", index=False)

summary = pd.DataFrame({
    "issue_type": [
        "Duplicate Records",
        "Missing Critical Values",
        "Invalid Battery Usage",
        "Invalid Distance",
        "Invalid Bike IDs",
        "Invalid Dates",
        "Invalid Time Sequence"
    ],
    "count": [
        len(duplicate_rows),
        len(missing_values),
        len(invalid_battery),
        len(invalid_distance),
        len(invalid_bike),
        len(invalid_dates),
        len(invalid_timestamps)
    ]
})

summary.to_csv("output/validation_report.csv", index=False)

cleaned_df = df.copy()
cleaned_df["bike_id"] = cleaned_df["bike_id"].astype(str).str.upper()
cleaned_df = cleaned_df.drop_duplicates(subset=["bike_id", "trip_date", "start_time", "end_time"])
cleaned_df.to_csv("data/cleaned_bike_operations.csv", index=False)

print("Validation complete. Files saved in output/ and data/.")
