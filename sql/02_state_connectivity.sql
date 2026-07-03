-- State-level rail connectivity: how many stations and zones serve each state
-- Business question: which states have the widest rail network reach?

SELECT
    state,
    COUNT(*)                          AS station_count,
    COUNT(DISTINCT zone)              AS zones_serving
FROM stations
WHERE state IS NOT NULL
GROUP BY state
ORDER BY station_count DESC
LIMIT 20;
