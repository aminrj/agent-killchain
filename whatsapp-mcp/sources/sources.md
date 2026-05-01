# Sources: WhatsApp MCP Cross-Server Poisoning

Primary-source links and cached snapshots for the WhatsApp MCP killchain entry.

---

## Primary Sources

1. **[Invariant Labs — MCP Security Notification: Tool Poisoning Attacks](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)** — Original research and disclosure, April 2025. Documents the cross-server poisoning attack pattern and provides the first public demonstration.

2. **[Model Context Protocol specification](https://modelcontextprotocol.io/)** — The protocol that defines how MCP servers expose tools to hosts. The namespace design (or lack thereof) is central to this attack.

3. **[Snyk — agent-scan (formerly Invariant mcp-scan)](https://github.com/snyk/agent-scan)** — Open-source tool for detecting poisoned MCP tool descriptions. Originally developed by Invariant Labs, now maintained by Snyk. Recommended for users who want to audit their installed MCP servers.

---

## Cached Snapshots

| Source | Snapshot URL |
|--------|-------------|
| Invariant Labs blog post | [Cached snapshot](https://web.archive.org/web/2025/https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks) |
| agent-scan README | [Cached snapshot](https://web.archive.org/web/2025/https://github.com/snyk/agent-scan) |
