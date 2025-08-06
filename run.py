import yaml
from src.core.stream_processor import start_stream_processing

if __name__ == "__main__":
    with open("config/settings.yaml", "r") as f:
        config = yaml.safe_load(f)
    kafka_config = config["kafka"]
    start_stream_processing(kafka_config["brokers"], kafka_config["topic"])
