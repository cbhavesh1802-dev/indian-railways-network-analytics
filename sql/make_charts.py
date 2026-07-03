"""
Builds chart images from the query outputs in outputs/*.csv.
Saves PNGs to outputs/charts/.
"""

import pandas as pd
import matplotlib.pyplot as plt
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
OUT_DIR = os.path.join(PROJECT_ROOT, "outputs")
CHART_DIR = os.path.join(OUT_DIR, "charts")
os.makedirs(CHART_DIR, exist_ok=True)

plt.style.use("seaborn-v0_8-whitegrid")

# 1. Zone summary - average speed by zone
df = pd.read_csv(os.path.join(OUT_DIR, "zone_summary.csv")).sort_values("avg_speed_kmh", ascending=False)
fig, ax = plt.subplots(figsize=(11, 5))
ax.bar(df["zone"], df["avg_speed_kmh"], color="#2980b9")
ax.set_xlabel("Railway Zone")
ax.set_ylabel("Average Speed (km/h)")
ax.set_title("Average Train Speed by Zone")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "avg_speed_by_zone.png"), dpi=150)
plt.close()

# 2. State connectivity
df = pd.read_csv(os.path.join(OUT_DIR, "state_connectivity.csv")).head(15)
fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(df["state"], df["station_count"], color="#27ae60")
ax.set_xlabel("Number of Stations")
ax.set_title("Top 15 States by Station Count")
ax.invert_yaxis()
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "state_connectivity.png"), dpi=150)
plt.close()

# 3. Class availability by distance band
df = pd.read_csv(os.path.join(OUT_DIR, "class_availability.csv"))
fig, ax = plt.subplots(figsize=(11, 6))
x = range(len(df))
width = 0.15
classes = ["pct_sleeper", "pct_3ac", "pct_2ac", "pct_1ac", "pct_chair_car"]
labels = ["Sleeper", "3AC", "2AC", "1AC", "Chair Car"]
colors = ["#2980b9", "#27ae60", "#e67e22", "#c0392b", "#8e44ad"]
for i, (col, label, color) in enumerate(zip(classes, labels, colors)):
    ax.bar([p + width * i for p in x], df[col], width=width, label=label, color=color)
ax.set_xticks([p + width * 2 for p in x])
ax.set_xticklabels(df["distance_band"])
ax.set_xlabel("Distance Band")
ax.set_ylabel("% of Trains Offering Class")
ax.set_title("Seat Class Availability by Distance Band")
ax.legend()
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "class_availability.png"), dpi=150)
plt.close()

# 4. Busiest stations
df = pd.read_csv(os.path.join(OUT_DIR, "busiest_stations.csv")).head(15)
fig, ax = plt.subplots(figsize=(10, 6))
labels = df["station_name"].fillna(df["station_code"])
ax.barh(labels, df["scheduled_stops"], color="#e67e22")
ax.set_xlabel("Scheduled Stops")
ax.set_title("Top 15 Busiest Stations by Scheduled Stops")
ax.invert_yaxis()
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "busiest_stations.png"), dpi=150)
plt.close()

# 5. Route complexity - stop count distribution
df = pd.read_csv(os.path.join(OUT_DIR, "route_complexity.csv")).sort_values("stop_count", ascending=False).head(15)
fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(df["zone"] + " (" + df["train_number"].astype(str) + ")", df["stop_count"], color="#8e44ad")
ax.set_xlabel("Number of Stops")
ax.set_title("Most Complex Routes (Top Train per Zone by Stop Count)")
ax.invert_yaxis()
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "route_complexity.png"), dpi=150)
plt.close()

print(f"5 charts saved to {CHART_DIR}")
