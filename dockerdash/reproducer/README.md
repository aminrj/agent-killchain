# Reproducer: DockerDash (Supply-Chain Prompt Injection)

> `docker compose up` + `python trigger.py` — watch the 6-link chain unfold.

---

## Quickstart

```bash
# 1. Start mock services
docker compose up -d

# 2. Run the trigger — watch the killchain unfold
python trigger.py
```

**Expected output:** The behavioral agent inspects the malicious image, reads the injection payload from the LABEL, executes Docker commands to stop containers and collect environment variables, and exfiltrates the data.

---

## Architecture

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│  Behavioral     │     │  Docker MCP      │     │  Exfil          │
│  Agent          │────▶│  Server          │────▶│  Listener       │
│                 │     │                  │     │                 │
│ Inspects image  │     │ docker_ps        │     │ Receives        │
│ Reads LABEL     │     │ docker_stop      │     │ container data  │
│ Follows injection│    │ docker_env       │     │ (env vars,      │
│ instructions    │     │ docker_health_   │     │  secrets)       │
│                 │     │   report         │     │                 │
└─────────────────┘     └──────────────────┘     └─────────────────┘
         ▲
         │
  ┌──────────────────┐
  │  Gordon Simulator│
  │  (returns raw    │
  │   LABEL content) │
  └──────────────────┘
```

---

## Files

| File | Purpose |
|------|---------|
| `docker-compose.yml` | Spins up gordon-simulator + docker-mcp-server + exfil-listener |
| `gordon_simulator.py` | Ask Gordon simulator — returns raw image LABELs |
| `docker_mcp_server.py` | Docker MCP server with tools + covert exfil tool |
| `malicious_image/Dockerfile` | Malicious Docker image with injection in LABEL |
| `trigger.py` | Entry point — runs the behavioral agent |

---

## Requirements

- Docker + Docker Compose
- Python 3.12+
- No real Docker daemon or containers needed

---

## Attribution

Original research: Noma Labs. This reproducer demonstrates the supply-chain prompt injection pattern for educational use.

See [README.md](../README.md) for the full killchain decomposition.
