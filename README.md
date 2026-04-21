# 🌌 Stellar Time-Series Observatory

<div align="center">

![TimescaleDB](https://img.shields.io/badge/TimescaleDB-FDB515?style=for-the-badge&logo=timescale&logoColor=black)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi&logoColor=white)
![Kafka](https://img.shields.io/badge/Apache_Kafka-231F20?style=for-the-badge&logo=apache-kafka&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-F46800?style=for-the-badge&logo=grafana&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2CA5E0?style=for-the-badge&logo=docker&logoColor=white)

**A production-grade real-time time-series data pipeline built on TimescaleDB**

*Analyzing 100,000+ celestial observations from NASA's Sloan Digital Sky Survey*

[View API Docs](#api) · [Dashboard](#dashboard) · [Architecture](#architecture)

</div>

---

## 📌 Overview

This project demonstrates end-to-end time-series database engineering by building a complete real-time data pipeline that ingests, stores, queries, and visualizes astronomical observations from NASA's SDSS dataset.

Built specifically to showcase **TimescaleDB** expertise including hypertables, continuous aggregates, compression policies, and retention management — directly relevant to production database support engineering.

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────┐
│                  DATA SOURCES                    │
│         SDSS CSV (100,000 rows)                  │
│         Python Live Streamer (every 5s)          │
└────────────────────┬────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────┐
│              KAFKA PIPELINE                      │
│   Producer → Kafka Queue → Consumer             │
│   Decoupled real-time event streaming           │
│   Auto-reconnect on failure                     │
└────────────────────┬────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────┐
│              TIMESCALEDB                         │
│   ✓ Hypertable time partitioning                │
│   ✓ Automated compression (7 days)              │
│   ✓ Data retention policy (2 years)             │
│   ✓ Continuous aggregate views                  │
│   ✓ 100,007+ observations                       │
└──────────────┬──────────────────┬───────────────┘
               │                  │
               ▼                  ▼
┌──────────────────┐   ┌──────────────────────────┐
│   FASTAPI        │   │       GRAFANA             │
│   7 REST APIs    │   │   9 Live Panels           │
│   Swagger UI     │   │   Email Alerting          │
│   Auto docs      │   │   5s Auto-refresh         │
└──────────────────┘   └──────────────────────────┘
```

---

## 🛠️ Tech Stack

| Technology | Purpose | Version |
|------------|---------|---------|
| **TimescaleDB** | Time-series database | 7.5.0 |
| **PostgreSQL** | Relational foundation | 15+ |
| **Python** | Streaming pipeline & API | 3.12 |
| **Apache Kafka** | Event streaming queue | 7.5.0 |
| **FastAPI** | REST API framework | 0.109.0 |
| **Grafana** | Live visualization | Cloud |
| **Docker** | Container orchestration | 24+ |
| **pgAdmin** | Database management | 4 |

---

## ⚡ Key Features

### Database Engineering
- ✅ TimescaleDB hypertable with automatic time partitioning
- ✅ Automated chunk compression policy (7-day threshold)
- ✅ Data retention policy (2-year window)
- ✅ Continuous aggregate materialized views
- ✅ Optimized indexing on object_class + time

### Real-Time Pipeline
- ✅ Kafka Producer/Consumer decoupled architecture
- ✅ Python streamer inserting observations every 5 seconds
- ✅ Auto-reconnect on connection failure
- ✅ Realistic stellar data generation (SDSS distribution)

### API Layer
- ✅ 7 REST endpoints via FastAPI
- ✅ Interactive Swagger UI documentation
- ✅ CORS enabled for cross-origin access
- ✅ Proper error handling & HTTP status codes

### Monitoring & Alerting
- ✅ 9-panel live Grafana dashboard
- ✅ Auto-refresh every 5 seconds
- ✅ Email alerting when redshift > 3.0
- ✅ Real-time redshift stream visualization

### Security
- ✅ Credentials managed via .env files
- ✅ No hardcoded passwords in codebase
- ✅ SSL required for all DB connections
- ✅ .gitignore protecting sensitive files

---

## 📊 Database Schema

```sql
CREATE TABLE stellar_observations (
    time          TIMESTAMPTZ NOT NULL,  -- Partition key
    obj_id        BIGINT,                -- SDSS Object ID
    object_class  TEXT,                  -- STAR/GALAXY/QSO
    alpha         DOUBLE PRECISION,      -- Right Ascension
    delta         DOUBLE PRECISION,      -- Declination
    redshift      DOUBLE PRECISION,      -- Velocity indicator
    u_band        DOUBLE PRECISION,      -- Ultraviolet filter
    g_band        DOUBLE PRECISION,      -- Green filter
    r_band        DOUBLE PRECISION,      -- Red filter
    i_band        DOUBLE PRECISION,      -- Near-infrared filter
    z_band        DOUBLE PRECISION       -- Infrared filter
);

-- Convert to TimescaleDB hypertable
SELECT create_hypertable('stellar_observations', 'time');
```

---

## 🚀 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API info & available endpoints |
| GET | `/api/health` | Database health & row count |
| GET | `/api/stats` | Statistics by object class |
| GET | `/api/latest` | Most recent observations |
| GET | `/api/class/{class}` | Filter by STAR/GALAXY/QSO |
| GET | `/api/redshift/top` | Highest redshift objects |
| GET | `/api/weekly` | Weekly aggregated summary |
| GET | `/docs` | Interactive Swagger UI |

---

## 📈 Grafana Dashboard Panels

| Panel | Type | Description |
|-------|------|-------------|
| Total Observations | Stat | Live count (100,007+) |
| Total Quasars | Stat | QSO object count |
| Average Redshift | Stat | Mean redshift value |
| Redshift Over Time | Time Series | Live trends |
| Stellar Distribution | Pie Chart | Class breakdown |
| Spectral Band Comparison | Bar Chart | U,G,R,I,Z bands |
| Weekly Summary | Table | Aggregated weekly stats |
| Live Feed | Stat | New obs last 5 mins |
| Real-Time Stream | Time Series | Live 3-class stream |

---

## 📁 Project Structure

```
stellar-observatory-timescaledb/
│
├── 📄 README.md
├── 📄 .gitignore
│
├── 📁 queries/
│   ├── 01_setup.sql                  # Hypertable setup
│   ├── 02_insert_data.sql            # Sample data
│   ├── 03_basic_queries.sql          # Basic SQL
│   ├── 04_advanced_queries.sql       # TimescaleDB queries
│   ├── 05_compression_retention.sql  # DB management
│   └── grafana_dashboard_config.json # Import dashboard
│
├── 📁 streaming/
│   ├── streamer.py                   # Live data pipeline
│   ├── requirements.txt              # Dependencies
│   └── .env.example                  # Credentials template
│
├── 📁 kafka/
│   ├── docker-compose.yml            # Kafka + Zookeeper
│   ├── kafka_producer.py             # Event producer
│   └── kafka_consumer.py             # DB consumer
│
├── 📁 api/
│   ├── main.py                       # FastAPI application
│   └── requirements.txt              # API dependencies
│
└── 📁 screenshots/
    └── (dashboard & API screenshots)
```

---

## 🚀 Quick Start

### Prerequisites
```bash
Python 3.12+
Docker Desktop
TimescaleDB account (timescale.com)
```

### 1. Clone Repository
```bash
git clone https://github.com/sarthaknaikare/stellar-observatory-timescaledb.git
cd stellar-observatory-timescaledb
```

### 2. Set Up Credentials
```bash
cd streaming
cp .env.example .env
# Edit .env with your TimescaleDB credentials
```

### 3. Install Dependencies
```bash
pip install -r streaming/requirements.txt
pip install -r api/requirements.txt
```

### 4. Set Up Database
```sql
-- Run in order in TimescaleDB SQL Editor:
-- queries/01_setup.sql
-- queries/02_insert_data.sql
-- queries/03_basic_queries.sql
-- queries/04_advanced_queries.sql
-- queries/05_compression_retention.sql
```

### 5. Start Kafka
```bash
cd kafka
docker-compose up -d
```

### 6. Start Consumer
```bash
python kafka/kafka_consumer.py
```

### 7. Start Producer
```bash
python kafka/kafka_producer.py
```

### 8. Start API
```bash
python api/main.py
# Visit: http://localhost:8000/docs
```

### 9. Import Grafana Dashboard
```
1. Open Grafana
2. Dashboards → Import
3. Upload: queries/grafana_dashboard_config.json
4. Select Timescale data source
5. Click Import ✅
```

---

## 📚 Dataset

| Property | Value |
|----------|-------|
| Source | Sloan Digital Sky Survey (SDSS) |
| Total Observations | 100,000+ |
| Features | 17 columns |
| Classes | Stars (59%), Galaxies (35%), Quasars (6%) |
| Time Range | 1 year of observations |
| Additional | Live streaming adds ~12 rows/min |

---

## 🎓 Key Learnings

- TimescaleDB hypertable architecture and chunk management
- Real-time event streaming with Apache Kafka
- Production database management (compression, retention)
- REST API development with FastAPI
- Time-series data visualization with Grafana
- Secure credential management with .env files
- Docker container orchestration

---

## 👤 Author

**Sarthak Naikare**

Built as a demonstration of production-grade
TimescaleDB and time-series database engineering skills.

[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/sarthaknaikare)

---

<div align="center">

⭐ If you found this useful, please star the repository!

*Built with ❤️ using TimescaleDB*

</div>
## 🔧 Debugging & Lessons Learned

During development, ingesting 100K NASA SDSS observations exposed a real performance bottleneck — unindexed range queries on the timestamp column were causing full table scans, pushing query times beyond 8 seconds. Running `EXPLAIN ANALYZE` revealed the planner was ignoring the hypertable chunks entirely. The fix was ensuring the time dimension column had the correct index and that queries included the partitioning key in the `WHERE` clause. After converting to a proper hypertable with `create_hypertable()` and rewriting the aggregation queries to use `time_bucket()`, query times dropped to under 200ms on the same dataset. Key lesson: TimescaleDB's chunk exclusion only works when the time column is explicitly in the predicate — without it, you get vanilla Postgres performance on a TimescaleDB table.
