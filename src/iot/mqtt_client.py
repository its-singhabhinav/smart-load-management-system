
try:
    import paho.mqtt.client as mqtt
except Exception:
    mqtt = None

def build_client(host: str, port: int):
    if mqtt is None:
        return None
    client = mqtt.Client()
    client.connect(host, port, 60)
    return client

def publish(client, topic: str, payload: dict):
    if client is None:
        return
    client.publish(topic, json.dumps(payload))
