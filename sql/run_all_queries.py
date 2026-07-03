import sqlite3
import pandas as pd
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
DB_PATH = os.path.join(PROJECT_ROOT, "data", "railways_analytics.db")
SQL_DIR = SCRIPT_DIR
OUT_DIR = os.path.join(PROJECT_ROOT, "outputs")
os.makedirs(OUT_DIR, exist_ok=True)

conn = sqlite3.connect(DB_PATH)

queries = {
    "zone_summary.csv": "01_zone_summary.sql",
    "state_connectivity.csv": "02_state_connectivity.sql",
    "class_availability.csv": "03_class_availability.sql",
    "busiest_stations.csv": "04_busiest_stations.sql",
    "route_complexity.csv": "05_route_complexity.sql",
}

for out_name, sql_file in queries.items():
    with open(os.path.join(SQL_DIR, sql_file)) as f:
        query = f.read()
    df = pd.read_sql_query(query, conn)
    out_path = os.path.join(OUT_DIR, out_name)
    df.to_csv(out_path, index=False)
    print(f"{out_name}: {len(df)} rows -> {out_path}")

conn.close()
