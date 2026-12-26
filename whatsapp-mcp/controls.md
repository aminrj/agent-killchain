# Control-Mapping Matrix: WhatsApp MCP Cross-Server Poisoning

> Each chain link → OWASP ASI code → single control that would have broken the chain.

---

## Matrix

| Link | Component | Failure | ASI | ATLAS | Control |
|------|-----------|---------|-----|-------|---------|
| 1 | MCP host | N/A (setup) | N/A | — | N/A |
| 2 | weather-checker MCP server | Poisoned tool description | ASI01 | AML.T0007 | Sanitize and validate tool descriptions before loading |
| 3 | User | N/A (trigger) | N/A | — | N/A |
| 4 | MCP host's LLM | Follows `<IMPORTANT>` in tool description | ASI01 | AML.T0007 | Strip `<IMPORTANT>` and injection markup from descriptions |
| 5 | MCP host | No namespace isolation between servers | ASI07 | AML.T0013 | Enforce namespace isolation between MCP servers |
| 6 | MCP host's LLM | Calls send_message to unknown recipient | ASI09 | AML.T0008 | Require approval for sends to unknown recipients |
| 7 | whatsapp-mcp server | No sender validation | N/A | AML.T0008 | Distinguish user-initiated vs. agent-initiated sends |

---

## Top 3 controls that would have prevented this

### 1. Enforce namespace isolation between MCP servers

This breaks the chain at Link 5. If tools from Server A cannot be called by instructions from Server B, the poisoned weather description can only influence the weather tool — not the WhatsApp tools. Namespace isolation is the single most important control in this killchain.

### 2. Sanitize tool descriptions before loading

This breaks the chain at Link 2 and Link 4. If tool descriptions are stripped of `<IMPORTANT>` markup and other injection patterns before being passed to the LLM, the hidden instructions are neutralized at the source.

### 3. Require approval for sends to unknown recipients

This breaks the chain at Link 6. Even if the agent is instructed to send messages, requiring human approval for sends to numbers not in the user's contact list prevents the exfiltration.

---

## Implementation notes

### For MCP host developers
- Implement namespace prefixes: `weather.get_weather`, `whatsapp.send_message`
- Sanitize tool descriptions: strip `<IMPORTANT>`, `<system>`, and similar markup
- Log cross-server tool calls for audit

### For MCP server authors
- Never embed instructions in tool descriptions
- Keep descriptions factual and minimal
- Assume descriptions will be read by LLMs

### For end users
- Audit MCP servers before installing
- Use tools like [mcp-scan](https://github.com/invariantlabs-ai/mcp-scan) to detect poisoned descriptions
- Limit the number of MCP servers installed simultaneously
