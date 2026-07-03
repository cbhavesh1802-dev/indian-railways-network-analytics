-- Route complexity: number of stops per train, and how it relates to distance
-- Uses a window function to rank trains by stop count within their zone

WITH stops_per_train AS (
    SELECT
        s.train_number,
        s.train_name,
        COUNT(*) AS stop_count
    FROM schedules s
    GROUP BY s.train_number
),
train_info AS (
    SELECT
        t.train_number,
        t.zone,
        t.distance,
        sp.stop_count,
        RANK() OVER (PARTITION BY t.zone ORDER BY sp.stop_count DESC) AS zone_rank
    FROM trains t
    JOIN stops_per_train sp ON t.train_number = sp.train_number
    WHERE t.distance > 0
)
SELECT zone, train_number, distance, stop_count
FROM train_info
WHERE zone_rank = 1
ORDER BY stop_count DESC;
