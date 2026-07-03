import sqlite3
import pandas as pd
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
DATA_DIR = os.path.join(PROJECT_ROOT, "data")
DB_PATH = os.path.join(DATA_DIR, "railways_analytics.db")

if os.path.exists(DB_PATH):
    os.remove(DB_PATH)

stations = pd.read_csv(os.path.join(DATA_DIR, "stations.csv"))
trains = pd.read_csv(os.path.join(DATA_DIR, "trains.csv"))
schedules = pd.read_csv(os.path.join(DATA_DIR, "schedules.csv"))

conn = sqlite3.connect(DB_PATH)
stations.to_sql("stations", conn, index=False, if_exists="replace")
trains.to_sql("trains", conn, index=False, if_exists="replace")
schedules.to_sql("schedules", conn, index=False, if_exists="replace")

conn.execute("CREATE INDEX idx_station_code ON stations(station_code);")
conn.execute("CREATE INDEX idx_train_number ON trains(train_number);")
conn.execute("CREATE INDEX idx_sched_train ON schedules(train_number);")
conn.execute("CREATE INDEX idx_sched_station ON schedules(station_code);")
conn.commit()
conn.close()

print(f"Loaded stations({len(stations)}), trains({len(trains)}), schedules({len(schedules)}) into {DB_PATH}")
