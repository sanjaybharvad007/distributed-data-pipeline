
import time
import json
import random
from kafka import KafkaProducer
import os

broker = os.getenv('KAFKA_BROKER', 'localhost:9092')
print(f"Waiting for Kafka at {broker}...")
time.sleep(20) # Wait for Kafka to start

try:
    producer = KafkaProducer(
        bootstrap_servers=[broker],
        value_serializer=lambda x: json.dumps(x).encode('utf-8')
    )
    print("CONNECTED to Kafka!")
except Exception as e:
    print(f"FAILED to connect: {e}")

while True:
    data = {
        'id': random.randint(1000, 9999),
        'latency_ms': random.gauss(50, 10),
        'status': 'ERROR' if random.random() < 0.05 else 'OK',
        'timestamp': time.time()
    }
    producer.send('logs-topic', value=data)
    print(f"Sent: {data}")
    time.sleep(0.5)
