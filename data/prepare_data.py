"""
Converts the raw GeoJSON/JSON source files (data/raw/) into clean,
flat CSVs (data/) for SQL loading and analysis.
"""

import json
import csv
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RAW_DIR = os.path.join(SCRIPT_DIR, "raw")
OUT_DIR = SCRIPT_DIR

# --- Stations ---
with open(os.path.join(RAW_DIR, "stations.json")) as f:
    stations_raw = json.load(f)

stations_rows = []
for feat in stations_raw["features"]:
    p = feat["properties"]
    geom = feat.get("geometry")
    lon, lat = (geom["coordinates"] if geom else (None, None))
    stations_rows.append({
        "station_code": p.get("code"),
        "station_name": p.get("name"),
        "state": p.get("state"),
        "zone": p.get("zone"),
        "address": p.get("address"),
        "longitude": lon,
        "latitude": lat,
    })

with open(os.path.join(OUT_DIR, "stations.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(stations_rows[0].keys()))
    writer.writeheader()
    writer.writerows(stations_rows)

print(f"stations.csv: {len(stations_rows)} rows")

# --- Trains ---
with open(os.path.join(RAW_DIR, "trains.json")) as f:
    trains_raw = json.load(f)

trains_rows = []
for feat in trains_raw["features"]:
    p = feat["properties"]
    trains_rows.append({
        "train_number": p.get("number"),
        "train_name": p.get("name"),
        "type": p.get("type"),
        "zone": p.get("zone"),
        "from_station_code": p.get("from_station_code"),
        "from_station_name": p.get("from_station_name"),
        "to_station_code": p.get("to_station_code"),
        "to_station_name": p.get("to_station_name"),
        "departure": p.get("departure"),
        "arrival": p.get("arrival"),
        "duration_h": p.get("duration_h"),
        "duration_m": p.get("duration_m"),
        "distance": p.get("distance"),
        "first_ac": p.get("first_ac"),
        "second_ac": p.get("second_ac"),
        "third_ac": p.get("third_ac"),
        "sleeper": p.get("sleeper"),
        "chair_car": p.get("chair_car"),
        "first_class": p.get("first_class"),
    })

with open(os.path.join(OUT_DIR, "trains.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(trains_rows[0].keys()))
    writer.writeheader()
    writer.writerows(trains_rows)

print(f"trains.csv: {len(trains_rows)} rows")

# --- Schedules ---
with open(os.path.join(RAW_DIR, "schedules.json")) as f:
    schedules_raw = json.load(f)

with open(os.path.join(OUT_DIR, "schedules.csv"), "w", newline="", encoding="utf-8") as f:
    fieldnames = ["id", "train_number", "train_name", "station_code", "station_name",
                  "day", "arrival", "departure"]
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    for row in schedules_raw:
        writer.writerow({k: row.get(k) for k in fieldnames})

print(f"schedules.csv: {len(schedules_raw)} rows")
