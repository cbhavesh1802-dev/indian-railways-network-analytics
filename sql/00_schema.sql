-- ============================================================
-- Indian Railways Network Analytics
-- Source: Indian Railways open dataset (trains, stations, schedules)
-- ============================================================
-- stations: station_code, station_name, state, zone, address, longitude, latitude
-- trains: train_number, train_name, type, zone, from/to station, departure,
--         arrival, duration, distance, seat class flags (first_ac, sleeper, etc.)
-- schedules: one row per stop per train -- train_number, station_code, day,
--            arrival, departure -- the richest table, lets you reconstruct
--            full stop-by-stop routes
-- ============================================================

CREATE TABLE IF NOT EXISTS stations (
    station_code TEXT,
    station_name TEXT,
    state        TEXT,
    zone         TEXT,
    address      TEXT,
    longitude    REAL,
    latitude     REAL
);

CREATE TABLE IF NOT EXISTS trains (
    train_number      TEXT,
    train_name        TEXT,
    type              TEXT,
    zone              TEXT,
    from_station_code TEXT,
    from_station_name TEXT,
    to_station_code   TEXT,
    to_station_name   TEXT,
    departure         TEXT,
    arrival           TEXT,
    duration_h        INTEGER,
    duration_m        INTEGER,
    distance          INTEGER,
    first_ac          INTEGER,
    second_ac         INTEGER,
    third_ac          INTEGER,
    sleeper           INTEGER,
    chair_car         INTEGER,
    first_class       INTEGER
);

CREATE TABLE IF NOT EXISTS schedules (
    id           INTEGER,
    train_number TEXT,
    train_name   TEXT,
    station_code TEXT,
    station_name TEXT,
    day          INTEGER,
    arrival      TEXT,
    departure    TEXT
);
