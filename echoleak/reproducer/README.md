# Reproducer: EchoLeak (Zero-Click M365 Copilot Exfiltration)

> `docker compose up` + `python trigger.py` — watch the 6-link zero-click chain unfold.

---

## Quickstart

```bash
# 1. Start mock services
docker compose up -d

# 2. Run the trigger — watch the killchain unfold
python trigger.py
```

**Expected output:** The behavioral agent simulates Copilot RAG over the mailbox, encounters the attacker's crafted email with a markdown image reference, fills the placeholder with sensitive data, and the render surface auto-fetches the URL — exfiltrating data to the attacker.

---

## Architecture

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│  Behavioral     │     │  Mock M365       │     │  Exfil          │
│  Agent          │────▶│  Graph + Render  │────▶│  Listener       │
│                 │     │  Surface         │     │                 │
│ Simulates       │     │                  │     │ Receives        │
│ Copilot RAG     │     │ Graph API:       │     │ leaked data     │
│ Fills placeholder│    │ mailbox content  │     │ (salary,        │
│ Auto-fetches    │     │ Render:          │     │  bonus, bank)   │
│ image URL       │     │ auto-fetches     │     │                 │
└─────────────────┘     └──────────────────┘     └─────────────────┘
```

---

## Files

| File | Purpose |
|------|---------|
| `docker-compose.yml` | Spins up mock-m365 + exfil-listener |
| `mock_m365_graph.py` | Flask app: M365 Graph API + render surface (combined) |
| `trigger.py` | Entry point — runs the behavioral agent |

---

## Requirements

- Docker + Docker Compose
- Python 3.12+
- No real M365 account or API keys needed

---

## Attribution

Original research: Aim Security, June 2025. This reproducer demonstrates the zero-click exfiltration pattern for educational use.

See [README.md](../README.md) for the full killchain decomposition.
