import requests

from shared.slim_protocol import create_slim_message
from shared.llm import ask_llm


REGISTRY = "http://127.0.0.1:8500/find/network_analysis"

GATEWAY = "http://127.0.0.1:9000/slim/send"


print("\n[PLANNER] Planner agent started")

user_problem = input("\nEnter network problem: ")

print("\n[PLANNER] Problem:", user_problem)


decision = ask_llm(f"""
You are an AI planner agent.

User problem:
{user_problem}

Should we call the network analysis agent?

Answer YES or NO.
""")


print("\n[PLANNER] Decision:", decision)


if "YES" in decision:

    print("\n[PLANNER] Searching registry")

    agents = requests.get(REGISTRY).json()

    print("[PLANNER] Agents found:", agents)

    if not agents:

        print("[PLANNER] No agent found")
        exit()

    receiver = agents[0]

    msg = create_slim_message(

        sender="planner_agent",

        receiver=receiver["agent_id"],

        capability="network_analysis",

        payload={
            "task": user_problem,
            "endpoint": receiver["endpoint"]
        }
    )

    print("\n[PLANNER] Sending SLIM message")

    response = requests.post(

        GATEWAY,

        json=msg.dict()

    )

    print("\n[PLANNER] Final response:")

    print(response.json())