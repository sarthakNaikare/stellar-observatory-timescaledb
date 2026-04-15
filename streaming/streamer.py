# ================================================
# STELLAR OBSERVATORY — REAL-TIME DATA STREAMER
# Author: Sarthak Naikare
# Version 2.0 — Secure .env credentials
# ================================================

import psycopg2
import random
import time
import os
from datetime import datetime, timezone
from dotenv import load_dotenv

# ── Load credentials from .env ───────────────────
load_dotenv(
    dotenv_path=r'C:\Users\sarth\OneDrive\Desktop\stellar-observatory-timescaledb\streaming\.env'
)

# ── Verify credentials loaded ────────────────────
print(f"Connecting to: {os.getenv('DB_HOST')}")

# ── Database Connection ──────────────────────────
def connect_db():
    return psycopg2.connect(
        host     = os.getenv("DB_HOST"),
        port     = int(os.getenv("DB_PORT")),
        dbname   = os.getenv("DB_NAME"),
        user     = os.getenv("DB_USER"),
        password = os.getenv("DB_PASSWORD"),
        sslmode  = "require",
        keepalives          = 1,
        keepalives_idle     = 30,
        keepalives_interval = 10,
        keepalives_count    = 5
    )

# ── Generate Observation ─────────────────────────
def generate_observation():
    object_class = random.choices(
        ['STAR', 'GALAXY', 'QSO'],
        weights=[59, 35, 6]
    )[0]

    if object_class == 'STAR':
        redshift = random.uniform(0.0001, 0.005)
        u = random.uniform(15, 20)
    elif object_class == 'GALAXY':
        redshift = random.uniform(0.01, 0.8)
        u = random.uniform(18, 23)
    else:
        redshift = random.uniform(0.5, 3.5)
        u = random.uniform(18, 22)

    g = u - random.uniform(0.1, 1.5)
    r = g - random.uniform(0.1, 1.2)
    i = r - random.uniform(0.1, 0.9)
    z = i - random.uniform(0.1, 0.8)

    return {
        'time'        : datetime.now(timezone.utc),
        'obj_id'      : random.randint(100000, 999999),
        'object_class': object_class,
        'alpha'       : round(random.uniform(0, 360), 4),
        'delta'       : round(random.uniform(-90, 90), 4),
        'redshift'    : round(redshift, 6),
        'u_band'      : round(u, 4),
        'g_band'      : round(g, 4),
        'r_band'      : round(r, 4),
        'i_band'      : round(i, 4),
        'z_band'      : round(z, 4)
    }

# ── Insert Into TimescaleDB ──────────────────────
def insert_observation(conn, cursor, obs):
    cursor.execute("""
        INSERT INTO stellar_observations
        (time, obj_id, object_class, alpha, delta,
         redshift, u_band, g_band, r_band, i_band, z_band)
        VALUES
        (%(time)s, %(obj_id)s, %(object_class)s,
         %(alpha)s, %(delta)s, %(redshift)s,
         %(u_band)s, %(g_band)s, %(r_band)s,
         %(i_band)s, %(z_band)s)
    """, obs)
    conn.commit()

# ── Main Loop ────────────────────────────────────
def main():
    print("🌌 Stellar Observatory Streamer Started!")
    print("📡 Connecting to TimescaleDB...")

    conn   = None
    cursor = None

    try:
        conn   = connect_db()
        cursor = conn.cursor()
        print("✅ Connected successfully!")
        print("🔭 Streaming observations every 5 seconds...")
        print("   Press Ctrl+C to stop\n")

        count = 0

        while True:
            obs = generate_observation()
            insert_observation(conn, cursor, obs)
            count += 1

            print(
                f"[{count}] "
                f"{obs['time'].strftime('%H:%M:%S')} | "
                f"{obs['object_class']:<8} | "
                f"Redshift: {obs['redshift']:.4f} | "
                f"α: {obs['alpha']}°"
            )

            time.sleep(5)

    except KeyboardInterrupt:
        print(f"\n🛑 Stopped! Total inserted: {count}")

    except Exception as e:
        print(f"❌ Error: {e}")

    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None:
            conn.close()
            print("🔌 Connection closed")

if __name__ == "__main__":
    main()