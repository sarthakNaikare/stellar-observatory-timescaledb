-- ================================================
-- STELLAR OBSERVATORY — BASIC QUERIES
-- Author: Sarthak Naikare
-- ================================================

-- View all observations
SELECT * FROM stellar_observations
ORDER BY time DESC;

-- Count by object class
SELECT
    object_class,
    COUNT(*) AS total
FROM stellar_observations
GROUP BY object_class
ORDER BY total DESC;

-- Average redshift per class
SELECT
    object_class,
    ROUND(AVG(redshift)::numeric, 4) AS avg_redshift,
    COUNT(*) AS count
FROM stellar_observations
GROUP BY object_class
ORDER BY avg_redshift DESC;

-- Most recent 10 observations
SELECT
    time,
    object_class,
    redshift,
    alpha,
    delta
FROM stellar_observations
ORDER BY time DESC
LIMIT 10;

-- Objects in last 24 hours
SELECT *
FROM stellar_observations
WHERE time > NOW() - INTERVAL '24 hours'
ORDER BY time DESC;