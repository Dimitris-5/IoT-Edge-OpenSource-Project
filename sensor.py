import random
import time
import json
import paho.mqtt.client as mqtt

client = mqtt.Client()
client.connect("localhost", 1884, 60)

while True:
    temp = round(random.uniform(20, 40), 2)
    humidity = round(random.uniform(40, 90), 2)

    msg = json.dumps({
        "temperature": temp,
        "humidity": humidity
    })

    client.publish("edge/sensor/data", msg)
    print(msg)

    time.sleep(2)