-- ================================================
-- STELLAR OBSERVATORY — DATABASE SETUP
-- Author: Sarthak Naikare
-- Description: Creates hypertable for stellar
-- observations with optimized indexing
-- ================================================

-- Enable TimescaleDB extension
CREATE EXTENSION IF NOT EXISTS timescaledb;

-- Create main observations table
CREATE TABLE stellar_observations (
    time          TIMESTAMPTZ NOT NULL,
    obj_id        BIGINT,
    object_class  TEXT,
    alpha         DOUBLE PRECISION,
    delta         DOUBLE PRECISION,
    redshift      DOUBLE PRECISION,
    u_band        DOUBLE PRECISION,
    g_band        DOUBLE PRECISION,
    r_band        DOUBLE PRECISION,
    i_band        DOUBLE PRECISION,
    z_band        DOUBLE PRECISION
);

-- Convert to TimescaleDB hypertable
SELECT create_hypertable('stellar_observations', 'time');

-- Create optimized index
CREATE INDEX ON stellar_observations
(object_class, time DESC);