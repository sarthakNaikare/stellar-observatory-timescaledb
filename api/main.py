# ================================================
# STELLAR OBSERVATORY — FASTAPI LAYER
# Author: Sarthak Naikare
# Version 2.0 — Secure .env credentials
# ================================================

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import psycopg2
import psycopg2.extras
from datetime import datetime, timezone
from dotenv import load_dotenv
import os
import uvicorn

# ── Load credentials from .env ───────────────────
load_dotenv(
    dotenv_path=r'C:\Users\sarth\OneDrive\Desktop\stellar-observatory-timescaledb\streaming\.env'
)

# ── App Setup ────────────────────────────────────
app = FastAPI(
    title       = "🌌 Stellar Observatory API",
    description = """
REST API for the Stellar Time-Series Observatory.
Built on TimescaleDB analyzing 100,000+ 
celestial observations from NASA SDSS dataset.

Author: Sarthak Naikare
    """,
    version = "1.0.0"
)

# Allow all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins     = ["*"],
    allow_credentials = True,
    allow_methods     = ["*"],
    allow_headers     = ["*"],
)

# ── Database Connection ──────────────────────────
def get_db():
    return psycopg2.connect(
        host     = os.getenv("DB_HOST"),
        port     = int(os.getenv("DB_PORT")),
        dbname   = os.getenv("DB_NAME"),
        user     = os.getenv("DB_USER"),
        password = os.getenv("DB_PASSWORD"),
        sslmode  = "require"
    )

# ── Routes ───────────────────────────────────────

# 1. Root
@app.get("/")
def root():
    return {
        "message"  : "🌌 Stellar Observatory API",
        "author"   : "Sarthak Naikare",
        "status"   : "running",
        "version"  : "1.0.0",
        "database" : os.getenv("DB_HOST"),
        "endpoints": [
            "/api/health",
            "/api/stats",
            "/api/latest",
            "/api/observations",
            "/api/class/{object_class}",
            "/api/redshift/top",
            "/api/weekly",
            "/docs"
        ]
    }

# 2. Health Check
@app.get("/api/health")
def health_check():
    try:
        conn   = get_db()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT COUNT(*) FROM stellar_observations"
        )
        count = cursor.fetchone()[0]
        cursor.close()
        conn.close()
        return {
            "status"    : "✅ healthy",
            "database"  : "TimescaleDB connected",
            "total_rows": count,
            "timestamp" : datetime.now(timezone.utc).isoformat()
        }
    except Exception as e:
        raise HTTPException(
            status_code = 503,
            detail      = f"Database unhealthy: {str(e)}"
        )

# 3. Statistics
@app.get("/api/stats")
def get_stats():
    try:
        conn   = get_db()
        cursor = psycopg2.extras.RealDictCursor(conn)
        cursor.execute("""
            SELECT
                object_class,
                COUNT(*) AS total,
                ROUND(AVG(redshift)::numeric, 4)
                    AS avg_redshift,
                ROUND(MAX(redshift)::numeric, 4)
                    AS max_redshift,
                ROUND(MIN(redshift)::numeric, 4)
                    AS min_redshift
            FROM stellar_observations
            GROUP BY object_class
            ORDER BY total DESC
        """)
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return {
            "status": "success",
            "data"  : [dict(row) for row in rows]
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

# 4. Latest Observations
@app.get("/api/latest")
def get_latest(limit: int = 10):
    try:
        conn   = get_db()
        cursor = psycopg2.extras.RealDictCursor(conn)
        cursor.execute("""
            SELECT
                time,
                obj_id,
                object_class,
                redshift,
                alpha,
                delta
            FROM stellar_observations
            ORDER BY time DESC
            LIMIT %s
        """, (limit,))
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return {
            "status": "success",
            "count" : len(rows),
            "data"  : [dict(row) for row in rows]
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

# 5. Filter by Class
@app.get("/api/class/{object_class}")
def get_by_class(object_class: str, limit: int = 20):
    valid = ['STAR', 'GALAXY', 'QSO', 'QUASAR']
    if object_class.upper() not in valid:
        raise HTTPException(
            status_code = 400,
            detail      = f"Invalid class. Choose: {valid}"
        )
    try:
        conn   = get_db()
        cursor = psycopg2.extras.RealDictCursor(conn)
        cursor.execute("""
            SELECT
                time,
                obj_id,
                object_class,
                redshift,
                alpha,
                delta,
                u_band,
                g_band,
                r_band
            FROM stellar_observations
            WHERE object_class = %s
            ORDER BY time DESC
            LIMIT %s
        """, (object_class.upper(), limit))
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return {
            "status"      : "success",
            "object_class": object_class.upper(),
            "count"       : len(rows),
            "data"        : [dict(row) for row in rows]
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

# 6. Top Redshift
@app.get("/api/redshift/top")
def get_top_redshift(limit: int = 10):
    try:
        conn   = get_db()
        cursor = psycopg2.extras.RealDictCursor(conn)
        cursor.execute("""
            SELECT
                time,
                obj_id,
                object_class,
                redshift,
                alpha,
                delta
            FROM stellar_observations
            ORDER BY redshift DESC
            LIMIT %s
        """, (limit,))
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return {
            "status": "success",
            "count" : len(rows),
            "data"  : [dict(row) for row in rows]
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

# 7. Weekly Summary
@app.get("/api/weekly")
def get_weekly():
    try:
        conn   = get_db()
        cursor = psycopg2.extras.RealDictCursor(conn)
        cursor.execute("""
            SELECT
                time_bucket('7 days', time) AS week,
                object_class,
                COUNT(*) AS observations,
                ROUND(AVG(redshift)::numeric, 4)
                    AS avg_redshift,
                ROUND(MAX(redshift)::numeric, 4)
                    AS max_redshift
            FROM stellar_observations
            GROUP BY week, object_class
            ORDER BY week DESC
            LIMIT 21
        """)
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return {
            "status": "success",
            "count" : len(rows),
            "data"  : [dict(row) for row in rows]
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

# ── Run Server ───────────────────────────────────
if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host   = "0.0.0.0",
        port   = 8000,
        reload = True
    )