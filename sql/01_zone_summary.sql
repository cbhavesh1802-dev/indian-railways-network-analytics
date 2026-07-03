-- Zone-level summary: train count, average distance, duration, and speed
-- Business question: which railway zones run the longest / fastest routes?

SELECT
    zone,
    COUNT(*)                                                   AS train_count,
    ROUND(AVG(distance), 1)                                    AS avg_distance_km,
    ROUND(AVG(duration_h + duration_m / 60.0), 2)              AS avg_duration_hrs,
    ROUND(AVG(distance) / NULLIF(AVG(duration_h + duration_m / 60.0), 0), 1) AS avg_speed_kmh
FROM trains
WHERE zone IS NOT NULL AND distance > 0
GROUP BY zone
ORDER BY train_count DESC;
