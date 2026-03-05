from fastapi import FastAPI
import requests

from shared.slim_protocol import SlimEnvelope

app = FastAPI()

tasks = {}


@app.post("/slim/send")
def send_slim(msg: SlimEnvelope):

    print("\n[SLIM TRANSPORT] Message received")
    print(msg)

    receiver_url = msg.payload["endpoint"]

    print("[SLIM TRANSPORT] Forwarding to:", receiver_url)

    tasks[msg.message_id] = "running"

    response = requests.post(receiver_url, json=msg.dict())

    tasks[msg.message_id] = "completed"

    print("[SLIM TRANSPORT] Task completed:", msg.message_id)

    return response.json()


@app.get("/tasks")
def get_tasks():

    return tasks