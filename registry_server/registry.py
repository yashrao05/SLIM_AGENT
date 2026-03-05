from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

registry = {}


class Agent(BaseModel):

    agent_id: str
    name: str
    capabilities: list
    endpoint: str


@app.post("/register")
def register(agent: Agent):

    print("\n[REGISTRY] Registering agent")
    print(agent)

    registry[agent.agent_id] = agent.dict()

    print("\n[REGISTRY] Current agents")
    print(registry)

    return {"status": "registered", "agent": agent.agent_id}


@app.get("/agents")
def list_agents():

    return registry


@app.get("/find/{capability}")
def find_agent(capability: str):

    print("\n[REGISTRY] Searching capability:", capability)

    results = []

    for agent in registry.values():

        if capability in agent["capabilities"]:

            results.append(agent)

    print("[REGISTRY] Found:", results)

    return results