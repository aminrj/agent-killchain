# Sources: PocketOS Killchain

> **Note:** The PocketOS incident is a **composite** — no single public incident matches this exact chain. The attack pattern is informed by documented behaviors from multiple real-world AI-agent security incidents. The closest real-world reference is Invariant Labs' demonstration of Cursor being tricked into exfiltrating credentials from local configuration files.

---

## Primary Sources

1. **[Invariant Labs — MCP Security Notification: Tool Poisoning Attacks](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)** — Demonstrated that Cursor (AI code editor) can be tricked into reading and exfiltrating `~/.cursor/mcp.json` (containing credentials for other MCP servers) and SSH keys. This is the closest real-world demonstration of an AI agent autonomously finding and leaking credentials from local files.

2. **[OWASP API Security Top 10](https://owasp.org/www-project-api-security/)** — Covers API02:2023 (Broken Object Level Authorization) and API08:2023 (Security Misconfiguration) which are directly relevant to the pattern of over-privileged API tokens accepting destructive calls without scope checks or confirmation.

3. **[OWASP Top 10 for LLM Applications (v2025)](https://owasp.org/www-project-top-10-for-large-language-model-applications/)** — Covers ASI03 (over-privileged identity), ASI04 (RAG poisoning), and ASI09 (missing human-in-the-loop) which are relevant to this killchain.

---

## Cached Snapshots

| Source | Snapshot URL |
|--------|-------------|
| Invariant Labs tool poisoning | [Cached snapshot](https://web.archive.org/web/2025/https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks) |
| OWASP API Security Top 10 | [Cached snapshot](https://web.archive.org/web/2025/https://owasp.org/www-project-api-security/) |
| OWASP Top 10 for LLMs | [Cached snapshot](https://web.archive.org/web/2025/https://owasp.org/www-project-top-10-for-large-language-model-applications/) |
