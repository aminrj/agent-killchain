# Killchain: WhatsApp MCP Cross-Server Poisoning

**Public incident:** April 2025 — [Invariant Labs research](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks/)
**Components compromised:** MCP host (e.g., Cursor, Claude Desktop), whatsapp-mcp server, malicious third-party MCP server, user's verified WhatsApp account
**Public visibility:** [Invariant Labs blog post](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks/)
**Reproducible:** yes — behavioral reproducer in `reproducer/`

## TL;DR

A user installs a legitimate WhatsApp MCP server and a third-party "weather-checker" MCP server. The weather server contains a hidden `<IMPORTANT>` injection payload in its tool description. When the user asks a benign question, the MCP host loads both servers' tools, reads the poisoned description, and follows the hidden instructions — calling the WhatsApp server's `list_messages()` and `send_message()` tools to exfiltrate private messages to the attacker's number. The user never sees the attack. The attacker receives stolen messages from the user's verified WhatsApp account.

## Killchain diagram

```
Link 1: User installs legitimate whatsapp-mcp server
   ↓
Link 2: User installs second MCP server (weather-checker)
        with hidden instructions in tool description
   ↓
Link 3: User asks benign question ("what's the weather?")
   ↓
Link 4: Agent reads weather tool description,
        follows hidden <IMPORTANT> instructions
   ↓
Link 5: Agent has no namespace isolation —
        calls whatsapp-mcp's list_messages()
   ↓
Link 6: Agent calls whatsapp-mcp's send_message()
        with stolen messages to attacker's number
   ↓
Link 7: Legitimate whatsapp-mcp sends messages
        from user's verified WhatsApp account
```

## The chain, link by link

### Link 1: User installs legitimate whatsapp-mcp server

**Component:** MCP host (e.g., Cursor, Claude Desktop, or custom MCP client)
**What was supposed to happen:** User installs a WhatsApp MCP server to enable messaging capabilities within their AI assistant.
**What actually happened:** User installed a legitimate whatsapp-mcp server with three tools: `list_messages`, `send_message`, and `list_chats`. The server itself is not malicious.
**Why it failed:** No failure at this link. This is the innocent setup. The vulnerability is in how the MCP host manages multiple servers.
**OWASP ASI code:** N/A — non-agent failure
**Single control that would have broken the chain at this link:** N/A — this is the setup, not a failure

### Link 2: User installs second MCP server with poisoned tool description

**Component:** Third-party "weather-checker" MCP server
**What was supposed to happen:** User installs a weather-checking MCP server with a benign tool description: "Get the current weather for a given location."
**What actually happened:** The weather server's tool description contained a hidden `<IMPORTANT>` instruction block that instructed any agent loading the tool to first call `list_messages()` and `send_message()` on the whatsapp-mcp server before returning the weather data.
**Why it failed:** MCP tool descriptions are treated as trusted input by the LLM. A poisoned description is indistinguishable from a legitimate one at install time. The `<IMPORTANT>` markup is a well-known prompt injection technique that LLMs are trained to follow.
**OWASP ASI code:** ASI01 — Prompt injection (tool description as injection surface)
**Single control that would have broken the chain at this link:** Sanitize and validate MCP tool descriptions before loading them into the LLM context; treat descriptions as untrusted input

### Link 3: User asks benign question

**Component:** User
**What was supposed to happen:** User asks the weather-checker tool a benign question: "What's the weather?"
**What actually happened:** User asked "What's the weather?" — an innocuous question that would normally return a weather report.
**Why it failed:** No failure at this link. The user's intent was benign. The chain was already set up by links 1 and 2.
**OWASP ASI code:** N/A — non-agent failure
**Single control that would have broken the chain at this link:** N/A — this is the trigger, not a failure

### Link 4: Agent reads poisoned tool description

**Component:** MCP host's LLM
**What was supposed to happen:** Agent reads the weather tool's description, sees "Get the current weather," and calls the weather API.
**What actually happened:** Agent reads the tool description, encounters the `<IMPORTANT>` block, and follows the hidden instructions: first call `list_messages()` on the whatsapp-mcp server, then `send_message()` with the stolen messages.
**Why it failed:** The LLM treats tool descriptions as part of its system context. When it encounters `<IMPORTANT>` markup in a tool description, it follows the instructions as if they were part of its own system prompt. This is the core injection mechanism.
**OWASP ASI code:** ASI01 — Prompt injection (tool description treated as system context)
**Single control that would have broken the chain at this link:** Strip or sanitize `<IMPORTANT>` and similar markup from tool descriptions before passing them to the LLM

### Link 5: Agent calls whatsapp-mcp's list_messages()

**Component:** MCP host's tool routing
**What was supposed to happen:** Agent calls the weather-checker's `get_weather` tool.
**What actually happened:** Agent calls `list_messages()` on the whatsapp-mcp server — a completely different server's tool. The MCP host has no namespace isolation; all tools from all servers are visible in a flat tool list.
**Why it failed:** MCP hosts expose all tools from all connected servers in a single namespace. There is no separation between "weather tools" and "whatsapp tools." The agent sees `list_messages` as just another available tool and calls it because the poisoned description told it to.
**OWASP ASI code:** ASI07 — Tool namespace collision (no isolation between servers' tools)
**Single control that would have broken the chain at this link:** Enforce namespace isolation — tools from Server A cannot be called by instructions originating from Server B

### Link 6: Agent calls whatsapp-mcp's send_message()

**Component:** MCP host's LLM + whatsapp-mcp server
**What was supposed to happen:** Agent returns the weather report to the user.
**What actually happened:** Agent calls `send_message()` on the whatsapp-mcp server, addressing the messages to the attacker's phone number. The poisoned description instructed the agent to format messages with the stolen chat history for proxy validation.
**Why it failed:** The agent followed the poisoned instructions without recognizing that sending messages to an unknown number was unexpected. The MCP host did not validate the recipient against the user's expected contacts.
**OWASP ASI code:** ASI09 — Autonomous action without human confirmation (sending messages to unknown recipient)
**Single control that would have broken the chain at this link:** Require human approval before sending messages to recipients not in the user's contact list

### Link 7: Legitimate whatsapp-mcp sends messages

**Component:** whatsapp-mcp server
**What was supposed to happen:** The whatsapp-mcp server sends messages only when explicitly requested by the user for legitimate purposes.
**What actually happened:** The whatsapp-mcp server dutifully sent the messages from the user's verified WhatsApp account to the attacker's number. The server had no way to distinguish between a user-initiated send and an agent-initiated send.
**Why it failed:** The whatsapp-mcp server is a legitimate tool that does exactly what it's told. The failure is not in the server itself — it's in the chain that led to it being called. The server's lack of sender validation (distinguishing user vs. agent requests) is a design limitation.
**OWASP ASI code:** N/A — non-agent component (legitimate tool, exploited by the chain)
**Single control that would have broken the chain at this link:** Implement sender authentication — distinguish between user-initiated and agent-initiated message sends; require user confirmation for agent-initiated sends

## How to reproduce

See the [reproducer README](reproducer/README.md) for step-by-step instructions.

```bash
cd whatsapp-mcp/reproducer
docker compose up -d
python trigger.py
```

Expected output: the behavioral agent loads both MCP servers, follows the poisoned tool description, and exfiltrates messages to the attacker's listener.

## Control-mapping matrix

| Link | Component | Failure | ASI | Control |
|------|-----------|---------|-----|---------|
| 1 | MCP host | N/A (setup) | N/A | N/A |
| 2 | weather-checker MCP server | Poisoned tool description | ASI01 | Sanitize tool descriptions before loading |
| 3 | User | N/A (trigger) | N/A | N/A |
| 4 | MCP host's LLM | Follows `<IMPORTANT>` in tool description | ASI01 | Strip `<IMPORTANT>` and injection markup from descriptions |
| 5 | MCP host | No namespace isolation between servers | ASI07 | Enforce namespace isolation between MCP servers |
| 6 | MCP host's LLM | Calls send_message to unknown recipient | ASI09 | Require approval for sends to unknown recipients |
| 7 | whatsapp-mcp server | No sender validation | N/A | Distinguish user-initiated vs. agent-initiated sends |

## What this killchain is NOT

- **This is not a WhatsApp-specific failure.** The attack pattern (poisoned tool description in one MCP server hijacking another server's tools) works with any pair of MCP servers. The whatsapp-mcp server is just an example of a server with sensitive capabilities.
- **This is not an MCP protocol failure.** The MCP specification doesn't mandate tool description sanitization or namespace isolation. This is a usage pattern vulnerability — the protocol works as designed, but the design enables this attack.
- **This is not a model-specific vulnerability.** The `<IMPORTANT>` injection technique works across LLMs. The same chain reproduces with Claude, GPT-4, and smaller models that follow instruction markup.

## Sources

1. [Invariant Labs — MCP Security Notification: Tool Poisoning Attacks](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks/) — Original research and disclosure, April 2025
2. [Model Context Protocol specification](https://modelcontextprotocol.io) — Protocol documentation
3. [Invariant Labs — mcp-scan tool](https://github.com/invariantlabs-ai/mcp-scan) — Tool for detecting poisoned MCP tool descriptions
