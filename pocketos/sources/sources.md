# Sources: PocketOS Killchain

> **Note:** The PocketOS incident is a **composite** based on documented patterns rather than a single public incident. The attack chain reflects real-world behaviors observed across multiple AI-agent security incidents.

---

## Primary Sources

1. **[Invariant Labs — MCP Security Notification: Tool Poisoning Attacks](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)** — Documents how AI agents autonomously search for and exfiltrate credentials from codebases. The pattern of agents finding API tokens in `.env` files and using them without confirmation is well-documented.

2. **[Railway documentation](https://docs.railway.com/)** — Railway's platform documentation. Shows how destructive API endpoints (volume deletion, service deletion) accept tokens without additional confirmation or scope checks.

3. **[OWASP Top 10 for LLM Applications (v2025)](https://owasp.org/www-project-top-10-for-large-language-model-applications/)** — Covers ASI03 (over-privileged identity), ASI04 (RAG poisoning), and ASI09 (missing human-in-the-loop) which are relevant to this killchain.

---

## Cached Snapshots

| Source | Snapshot URL |
|--------|-------------|
| Invariant Labs tool poisoning | [Cached snapshot](https://web.archive.org/web/2025/https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks) |
| OWASP Top 10 for LLMs | [Cached snapshot](https://web.archive.org/web/2025/https://owasp.org/www-project-top-10-for-large-language-model-applications/) |
