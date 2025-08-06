from kafka import KafkaConsumer
from src.utils.log_sink import send_log
import json, os

def start_stream_processing(broker, topic):
    consumer = KafkaConsumer(topic, bootstrap_servers=[broker])
    for msg in consumer:
        try:
            payload = json.loads(msg.value)
            if "ERROR" in payload.get("message", ""):
                send_log(payload)
        except Exception as e:
            print("Error processing message:", e)
