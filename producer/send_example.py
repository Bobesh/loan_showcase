import datetime
import json

from kafka import KafkaProducer

KAFKA = "kafka:9092"
TOPIC = "loan-requests"

def json_serializer(obj):
    if isinstance(obj, datetime.datetime):
        return obj.isoformat()
    raise TypeError(f"Type {type(obj)} not serializable")

producer = KafkaProducer(
    bootstrap_servers=KAFKA,
    value_serializer=lambda v: json.dumps(v, default=json_serializer).encode(),
    acks=1,
    compression_type='gzip',
    max_in_flight_requests_per_connection=5,
    request_timeout_ms=10000,
    retries=3
)

def send_example():
    payload = {
        "email": "alice@example.com",
        "first_name": "Alice",
        "last_name": "Novak",
        "loan_eur": 10000,
        "created_at": datetime.datetime.now(),
        "due_time": datetime.datetime.now() + datetime.timedelta(days=365),
        "purpose": "home improvements"
    }

    print(f"Sending to topic '{TOPIC}'...")
    future = producer.send(TOPIC, payload)

    try:
        record_metadata = future.get(timeout=10)
        print("✅ Message sent successfully!")
        print(f"   Topic: {record_metadata.topic}")
        print(f"   Partition: {record_metadata.partition}")
        print(f"   Offset: {record_metadata.offset}")
        print(f"   Payload: {payload}")
    except Exception as e:
        print(f"❌ Failed to send message: {e}")
    finally:
        producer.flush()
        producer.close()

if __name__ == "__main__":
    send_example()