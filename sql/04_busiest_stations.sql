-- Busiest stations by number of scheduled stops
-- Business question: which stations see the most train traffic?

SELECT
    s.station_code,
    st.station_name,
    st.state,
    st.zone,
    COUNT(*) AS scheduled_stops
FROM schedules s
LEFT JOIN stations st ON s.station_code = st.station_code
GROUP BY s.station_code
ORDER BY scheduled_stops DESC
LIMIT 20;
