-- Seat class availability by distance band
-- Business question: how does available seating class change as routes get longer?

SELECT
    CASE
        WHEN distance < 200   THEN '01: <200km'
        WHEN distance < 500   THEN '02: 200-500km'
        WHEN distance < 1000  THEN '03: 500-1000km'
        WHEN distance < 2000  THEN '04: 1000-2000km'
        ELSE                       '05: 2000km+'
    END                                                        AS distance_band,
    COUNT(*)                                                   AS train_count,
    ROUND(100.0 * SUM(CASE WHEN sleeper = 1 THEN 1 ELSE 0 END) / COUNT(*), 1)     AS pct_sleeper,
    ROUND(100.0 * SUM(CASE WHEN third_ac = 1 THEN 1 ELSE 0 END) / COUNT(*), 1)    AS pct_3ac,
    ROUND(100.0 * SUM(CASE WHEN second_ac = 1 THEN 1 ELSE 0 END) / COUNT(*), 1)   AS pct_2ac,
    ROUND(100.0 * SUM(CASE WHEN first_ac = 1 THEN 1 ELSE 0 END) / COUNT(*), 1)    AS pct_1ac,
    ROUND(100.0 * SUM(CASE WHEN chair_car = 1 THEN 1 ELSE 0 END) / COUNT(*), 1)   AS pct_chair_car
FROM trains
WHERE distance > 0
GROUP BY distance_band
ORDER BY distance_band;
