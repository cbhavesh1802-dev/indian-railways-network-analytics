# Indian Railways Network Analytics

SQL-driven analysis of India's rail network -- trains, stations, and stop-level schedules -- built with SQL, Python, and Power BI.

## Overview

This project analyzes 5,208 trains, 8,990 stations, and 417,000+ scheduled stops to answer the questions a transport analyst would ask: which zones run the fastest routes, which states have the widest rail reach, how does seat class availability change with distance, and which stations see the most traffic?

## Key Findings

- Average train speed varies by zone from roughly 42 km/h to 53 km/h, reflecting differences in route type and terrain across zones
- Seat class availability scales sharply with distance: under 200km, over 97% of trains have no AC or sleeper class at all (short-hop, chair-car/unreserved routes); past 1000km, sleeper and 3AC availability exceeds 88%
- Kanpur Central, Itarsi Jn, Ghaziabad, Sahibabad, and Howrah Jn are the busiest stations by scheduled stop count
- Uttar Pradesh, Rajasthan, and Gujarat have the highest station counts among all states
- Data quality note: roughly 51% of station records are missing state and zone metadata in the source dataset -- this affects any analysis joining schedules to station-level state/zone data, and is called out directly rather than silently dropped

## Charts

![Average speed by zone](outputs/charts/avg_speed_by_zone.png)
![State connectivity](outputs/charts/state_connectivity.png)
![Class availability by distance band](outputs/charts/class_availability.png)
![Busiest stations](outputs/charts/busiest_stations.png)
![Route complexity](outputs/charts/route_complexity.png)

## Project Structure

    data/raw/      original source JSON (trains, stations, schedules)
    data/          flattened CSVs (trains.csv, stations.csv, schedules.csv) + prepare_data.py
    sql/           schema, analysis queries, load_db.py, run_all_queries.py, make_charts.py
    outputs/       query result CSVs + chart images (outputs/charts/)

## How to Run

    pip install -r requirements.txt
    python3 data/prepare_data.py
    python3 sql/load_db.py
    python3 sql/run_all_queries.py
    python3 sql/make_charts.py

## Methodology Notes

Speed is derived as distance divided by scheduled duration (not accounting for stop dwell time). Route complexity uses `RANK() OVER (PARTITION BY zone ORDER BY stop_count DESC)` to surface the most complex route within each railway zone. Busiest stations are counted from the schedules table (one row per stop per train), joined back to station metadata where available.

## Data Source

Raw source files (`data/raw/*.json`) are not committed to this repo due to size (~98MB combined). The flattened, analysis-ready CSVs (`data/*.csv`) are committed and are what the SQL pipeline actually runs on. If you have the original JSON files, `data/prepare_data.py` will regenerate the CSVs from scratch.

## Tech Stack

SQL (SQLite, window functions, CTEs) - Python (Pandas, NumPy) - Power BI - Excel
