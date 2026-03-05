# SLIM Agent Communication System

This project demonstrates a simplified implementation of SLIM-based agent-to-agent communication.

## Architecture

Agent A → SLIM Gateway → Agent B

Agents communicate using structured SLIM messages wrapped in SLIM envelopes.

## Components

- Agent A (Planner Agent)
- Agent B (Worker Agent)
- SLIM Gateway
- Registry Server
- Shared SLIM Protocol

## Workflow

1. User sends task to Agent A
2. Agent A creates SLIM message
3. SLIM Gateway routes message
4. Agent B executes task
5. Response sent back through SLIM Gateway

## Run the System

Start services:
uvicorn registry_server.registry:app --port 8500
uvicorn slim_gateway.gateway:app --port 9000
uvicorn agent_B.agent:app --port 8001
python -m agent_A.agent"# SLIM_AGENT" 
