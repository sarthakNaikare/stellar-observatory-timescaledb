-- ================================================
-- STELLAR OBSERVATORY — COMPRESSION & RETENTION
-- Author: Sarthak Naikare
-- Description: Production-grade database
-- lifecycle management using TimescaleDB
-- enterprise features
-- ================================================

-- Enable compression with optimal settings
ALTER TABLE stellar_observations
SET (
    timescaledb.compress,
    timescaledb.compress_segmentby = 'object_class',
    timescaledb.compress_orderby   = 'time DESC'
);

-- Verify compression settings
SELECT * FROM timescaledb_information.compression_settings
WHERE hypertable_name = 'stellar_observations';

-- Add automatic compression policy (7 days)
SELECT add_compression_policy(
    'stellar_observations',
    INTERVAL '7 days'
);

-- Add data retention policy (2 years)
SELECT add_retention_policy(
    'stellar_observations',
    INTERVAL '2 years'
);

-- Verify policies created
SELECT *
FROM timescaledb_information.jobs
WHERE proc_name IN (
    'policy_compression',
    'policy_retention'
);

-- Check compression statistics
SELECT
    pg_size_pretty(
        before_compression_total_bytes
    ) AS "Before Compression",
    pg_size_pretty(
        after_compression_total_bytes
    ) AS "After Compression",
    ROUND(
        (1 - after_compression_total_bytes::numeric /
        before_compression_total_bytes) * 100, 2
    ) AS "Space Saved %"
FROM chunk_compression_stats('stellar_observations');