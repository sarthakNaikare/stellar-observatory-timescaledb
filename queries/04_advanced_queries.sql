-- ================================================
-- STELLAR OBSERVATORY — ADVANCED TIMESCALEDB
-- Author: Sarthak Naikare
-- Description: TimescaleDB specific queries
-- showcasing time-series capabilities
-- ================================================

-- Weekly time bucket aggregation
SELECT
    time_bucket('7 days', time) AS week,
    object_class,
    COUNT(*) AS total_observed,
    ROUND(AVG(redshift)::numeric, 4) AS avg_redshift,
    ROUND(MAX(redshift)::numeric, 4) AS max_redshift,
    ROUND(MIN(redshift)::numeric, 4) AS min_redshift
FROM stellar_observations
GROUP BY week, object_class
ORDER BY week DESC;

-- Continuous aggregate view
CREATE MATERIALIZED VIEW weekly_stellar_summary
WITH (timescaledb.continuous) AS
SELECT
    time_bucket('7 days', time) AS bucket,
    object_class,
    COUNT(*) AS observations,
    AVG(redshift) AS avg_redshift,
    MAX(redshift) AS max_redshift,
    MIN(redshift) AS min_redshift
FROM stellar_observations
GROUP BY bucket, object_class;

-- Query continuous aggregate
SELECT * FROM weekly_stellar_summary
ORDER BY bucket DESC;

-- Spectral band analysis
SELECT
    object_class,
    ROUND(AVG(u_band)::numeric, 2) AS "U Band",
    ROUND(AVG(g_band)::numeric, 2) AS "G Band",
    ROUND(AVG(r_band)::numeric, 2) AS "R Band",
    ROUND(AVG(i_band)::numeric, 2) AS "I Band",
    ROUND(AVG(z_band)::numeric, 2) AS "Z Band"
FROM stellar_observations
GROUP BY object_class
ORDER BY object_class;

-- Color index feature engineering
SELECT
    time_bucket('1 week', time) AS week,
    object_class,
    ROUND(AVG(g_band - r_band)::numeric, 4)
        AS avg_color_index,
    ROUND(AVG(u_band - r_band)::numeric, 4)
        AS avg_uv_index
FROM stellar_observations
GROUP BY week, object_class
ORDER BY week DESC;

-- Real-time observations last 5 minutes
SELECT
    time,
    object_class,
    redshift,
    alpha,
    delta
FROM stellar_observations
WHERE time > NOW() - INTERVAL '5 minutes'
ORDER BY time DESC;