from fastapi import FastAPI
from pydantic import BaseModel
import requests

from shared.slim_protocol import SlimEnvelope
from shared.llm import ask_llm

app = FastAPI()

REGISTRY = "http://127.0.0.1:8500/register"


class Message(BaseModel):

    slim_version: str
    message_id: str
    sender_agent: str
    receiver_agent: str
    message_type: str
    capability: str
    timestamp: str
    payload: dict


@app.on_event("startup")
def register():

    print("\n[WORKER] Starting worker agent")

    agent_metadata = {
        "agent_id": "network_agent",
        "name": "Network Diagnosis Agent",
        "capabilities": ["network_analysis"],
        "endpoint": "http://127.0.0.1:8001/slim/receive"
    }

    requests.post(REGISTRY, json=agent_metadata)

    print("[WORKER] Registered with registry")


@app.post("/slim/receive")
def receive(msg: Message):

    print("\n[WORKER] SLIM message received")
    print(msg)

    problem = msg.payload["task"]

    prompt = f"""
You are a network engineer.

Diagnose the following network problem:

{problem}
"""

    result = ask_llm(prompt)

    return {
        "message_id": msg.message_id,
        "status": "completed",
        "analysis": result
    }