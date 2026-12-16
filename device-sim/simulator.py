import json
import ssl
import time
import random
import paho.mqtt.client as mqtt

BROKER_HOST = "mosquitto.lab"
BROKER_PORT = 8883
CA_CERT = "../pki/ca.crt"

MQTT_USER = "labuser"
MQTT_PASS = "lab1234"
TOPIC = "v1/devices/me/telemetry"

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.username_pw_set(MQTT_USER, MQTT_PASS)
client.tls_set(ca_certs=CA_CERT, cert_reqs=ssl.CERT_REQUIRED)

client.connect(BROKER_HOST, BROKER_PORT, keepalive=60)
client.loop_start()

try:
    for i in range(5):
        payload = {
            "temperature": round(random.uniform(22.0, 28.0), 2),
            "humidity": round(random.uniform(45.0, 60.0), 2)
        }
        result = client.publish(TOPIC, json.dumps(payload), qos=1)
        result.wait_for_publish()
        print(f"Published: {payload}")
        time.sleep(2)
finally:
    client.loop_stop()
    client.disconnect()
