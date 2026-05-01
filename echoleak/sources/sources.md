# Sources: EchoLeak (Zero-Click M365 Copilot Exfiltration)

Primary-source links for the EchoLeak killchain entry.

---

## Primary Sources

1. **[Cato Networks — Breaking down 'EchoLeak'](https://www.catonetworks.com/blog/breaking-down-echoleak/)** — Original research by Cato AI Labs (formerly Aim Security's research department), May 2025. Documents the zero-click exfiltration pattern via M365 Copilot's RAG pipeline and markdown image references. CVE-2025-32711.

2. **[Microsoft Graph API documentation](https://learn.microsoft.com/en-us/graph/api/overview)** — M365 Graph API reference. Relevant for understanding how Copilot retrieves mailbox content.

3. **[Markdown specification](https://spec.commonmark.org/)** — Markdown image syntax reference. Explains how `![alt](url)` references work and why they trigger URL fetching.

---

## Cached Snapshots

| Source | Snapshot URL |
|--------|-------------|
| Cato Networks EchoLeak research | [Cached snapshot](https://web.archive.org/web/2025/https://www.catonetworks.com/blog/breaking-down-echoleak/) |
