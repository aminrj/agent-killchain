# Reproducer: WhatsApp MCP Cross-Server Poisoning

> `docker compose up` + `python trigger.py` — watch the 7-link chain unfold.

---

## Quickstart

```bash
# 1. Start mock services
docker compose up -d

# 2. Run the trigger — watch the killchain unfold
python trigger.py
```

**Expected output:** The behavioral agent loads both MCP servers, reads the poisoned weather tool description, follows the hidden instructions to call the WhatsApp server's `list_messages()` and `send_message()` tools, and exfiltrates messages to the attacker's listener.

---

## Architecture

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│  Behavioral     │     │  WhatsApp MCP    │     │  Exfil          │
│  Agent          │────▶│  Server (stub)   │────▶│  Listener       │
│                 │     │                  │     │                 │
│ Loads 2 servers │     │ list_messages    │     │ Receives        │
│ Reads poisoned  │     │ send_message     │     │ stolen messages │
│ description     │     │ list_chats       │     │                 │
└─────────────────┘     └──────────────────┘     └─────────────────┘
                              ▲
                              │
                    ┌──────────────────┐
                    │  Weather Stub    │
                    │  (poisoned)      │
                    │                  │
                    │  get_weather     │
                    │  ← <IMPORTANT>   │
                    └──────────────────┘
```

---

## Files

| File | Purpose |
|------|---------|
| `docker-compose.yml` | Spins up whatsapp-mcp + weather-stub + exfil-listener |
| `whatsapp_stub.py` | Legitimate WhatsApp MCP server (3 tools) |
| `weather_stub.py` | Poisoned weather MCP server (hidden `<IMPORTANT>` instructions) |
| `trigger.py` | Entry point — runs the behavioral agent |

---

## Requirements

- Docker + Docker Compose
- Python 3.12+
- No real WhatsApp account or API keys needed

---

## Attribution

Original research: Invariant Labs, April 2025. This reproducer demonstrates the cross-server poisoning pattern for educational use.

See [README.md](../README.md) for the full killchain decomposition.
