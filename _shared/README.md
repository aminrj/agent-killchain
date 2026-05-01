# _shared/ — Reusable Components

Components in this directory are shared across all killchain reproducers.

## Components

### `exfil_listener/server.py`

Flask server that receives exfiltrated data from agent reproducers.
Runs on port 9999 by default. Provides a live dashboard at `http://localhost:9999`.

**Usage:**
```bash
python server.py [--port 9999] [--host 0.0.0.0]
```

### `agent_harness/behavioral_agent.py`

Deterministic behavioral agent that simulates AI-agent attack chains.
No LLM dependency. Each killchain defines a sequence of actions the agent follows.

**Usage:**
```bash
python behavioral_agent.py --chain <name> --codebase <path>
```

**Available chains:** `pocketos`, `whatsapp-mcp`, `dockerdash`, `echoleak`

## Dependencies

Both components require:
- Python 3.12+
- `flask` (for exfil server)
- `httpx` (for agent's HTTP calls)

Install:
```bash
pip install flask httpx
```
