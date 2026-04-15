# ================================================
# STELLAR OBSERVATORY — KAFKA CONSUMER
# Author: Sarthak Naikare
# Version 2.0 — Secure .env credentials
# ================================================

import json
import os
import psycopg2
import time
from datetime import datetime, timezone
from kafka import KafkaConsumer
from dotenv import load_dotenv

# ── Load credentials from .env ───────────────────
load_dotenv(
    dotenv_path=r'C:\Users\sarth\OneDrive\Desktop\stellar-observatory-timescaledb\streaming\.env'
)

TOPIC = 'stellar_observations'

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

# ── Insert Observation ───────────────────────────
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

# ── Main Consumer Loop ───────────────────────────
def main():
    print("🎯 Kafka Consumer Started! (v2.0 Secure)")
    print(f"📥 Listening to topic: {TOPIC}")
    print(f"📡 Database: {os.getenv('DB_HOST')}")
    print("   Press Ctrl+C to stop\n")

    count = 0

    while True:
        conn   = None
        cursor = None

        try:
            print("📡 Connecting to TimescaleDB...")
            conn   = connect_db()
            cursor = conn.cursor()
            print("✅ Connected to TimescaleDB!")

            print("📡 Connecting to Kafka...")
            consumer = KafkaConsumer(
                TOPIC,
                bootstrap_servers  = ['localhost:9092'],
                value_deserializer = lambda m: json.loads(
                    m.decode('utf-8')
                ),
                auto_offset_reset  = 'latest',
                group_id           = 'stellar-consumer-group'
            )
            print("✅ Connected to Kafka!")
            print("🔭 Waiting for observations...\n")

            for message in consumer:
                obs = message.value
                obs['time'] = datetime.fromisoformat(
                    obs['time']
                )
                insert_observation(conn, cursor, obs)
                count += 1

                print(
                    f"[{count}] RECEIVED → "
                    f"{obs['object_class']:<8} | "
                    f"Redshift: {obs['redshift']:.4f} | "
                    f"✅ Inserted to DB"
                )

        except KeyboardInterrupt:
            print(f"\n🛑 Stopped! Total: {count}")
            break

        except Exception as e:
            print(f"❌ Error: {e}")
            print("🔄 Reconnecting in 5 seconds...")
            time.sleep(5)

        finally:
            if cursor:
                try: cursor.close()
                except: pass
            if conn:
                try: conn.close()
                except: pass

if __name__ == "__main__":
    main()