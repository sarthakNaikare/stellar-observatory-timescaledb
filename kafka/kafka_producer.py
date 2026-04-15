# ================================================
# STELLAR OBSERVATORY — KAFKA PRODUCER
# Author: Sarthak Naikare
# ================================================

import json
import random
import time
from datetime import datetime, timezone
from kafka import KafkaProducer

TOPIC = 'stellar_observations'

# ── Kafka Producer Setup ─────────────────────────
producer = KafkaProducer(
    bootstrap_servers=['localhost:9092'],
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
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
        'time'        : datetime.now(timezone.utc).isoformat(),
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

# ── Main Producer Loop ───────────────────────────
def main():
    print("🚀 Kafka Producer Started!")
    print(f"📡 Sending to topic: {TOPIC}")
    print("   Press Ctrl+C to stop\n")

    count = 0

    try:
        while True:
            obs = generate_observation()
            producer.send(TOPIC, value=obs)
            producer.flush()
            count += 1

            print(
                f"[{count}] SENT → "
                f"{obs['object_class']:<8} | "
                f"Redshift: {obs['redshift']:.4f} | "
                f"α: {obs['alpha']}°"
            )

            time.sleep(5)

    except KeyboardInterrupt:
        print(f"\n🛑 Stopped! Sent: {count}")

    finally:
        producer.close()
        print("🔌 Producer closed")

if __name__ == "__main__":
    main()