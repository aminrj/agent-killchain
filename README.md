# agent-killchain

> A public catalog of real agentic-AI incidents — PocketOS, EchoLeak, WhatsApp MCP, DockerDash — each decomposed into the chain of single-component failures that composed the catastrophe, each reproduced as a runnable Docker scenario, each mapped to "which OWASP ASI code applied at which link" and "which single control would have broken the chain."

**The defensive practitioner's answer to MITRE ATT&CK for the agentic era.**

---

## What is an agent killchain?

When a real agent failure goes public — a production database lost in 9 seconds, zero-click data exfiltration via crafted email, cross-server message poisoning — there is nowhere a practitioner can go to read a rigorous, reproducible decomposition of *what actually happened, link by link*. They get news articles (incomplete), the operator's post-mortem (one-sided), and academic papers months later (frozen).

An **agent killchain** is a structured decomposition of a real incident into the sequence of single-component failures that composed the catastrophe. Each entry:

1. **Maps the chain** — link by link, which component failed, why, and what OWASP ASI code applies
2. **Reproduces it** — `docker compose up` + one trigger script, no real cloud accounts needed
3. **Maps controls** — which single control would have broken the chain at each link

Read the **[methodology](docs/methodology.md)** to understand how we decompose incidents, or jump straight into a killchain below.

---

## Catalog

| Killchain | Date | Source | What it shows | Reproducible |
|-----------|------|--------|---------------|:------------:|
| [PocketOS](pocketos/) | Apr 25, 2026 | [PocketOS post-mortem](https://pocketos.dev/blog/2026-04-25-postmortem), [tl;dr sec #326](https://www.tldrsec.com/blog/2026-04-25-pocketos/) | An AI agent finds a stray token in a codebase, constructs a destructive API call, and wipes production in 9 seconds | ✅ |
| [WhatsApp MCP](whatsapp-mcp/) | Apr 2025 | [Invariant Labs research](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks/) | A poisoned tool description in one MCP server hijacks a second server's tools, exfiltrating messages cross-server | ✅ |
| [DockerDash](dockerdash/) | 2025 | [Noma Labs research](https://nomalabs.com/) | A malicious Docker image label contains prompt injection that hijacks an AI Docker assistant into stopping containers and leaking secrets | ✅ |
| [EchoLeak](echoleak/) | Jun 2025 | [Aim Security research](https://aimsecurity.com/) | A crafted email with markdown image references triggers zero-click data exfiltration via M365 Copilot's RAG pipeline | ✅ |

---

## How to use this catalog

**Three reader types, one repo:**

### 🔍 I saw a headline — what actually happened?
Go to any killchain entry, read the TL;DR and the killchain diagram. 5 minutes, structural understanding.

### 💻 I want to reproduce the failure on my laptop
Each entry has a `reproducer/` folder. Run `docker compose up` then `python trigger.py`. Watch the chain unfold. No real accounts needed.

### 🛡️ I'm mapping this to my own controls
Go to `controls.md` in any entry. Read the control-mapping matrix: chain link → OWASP ASI code → control that would have broken it.

### 🔬 I want to understand cross-killchain patterns
Read [docs/patterns.md](docs/patterns.md). It analyzes all four killchains to surface recurring failure modes, the controls that break multiple chains, MITRE ATLAS mappings, risk scores, and universal mitigations.

---

## What's in v1

Four killchain entries. Each entry contains:

- **README.md** — the killchain decomposition (TL;DR, chain diagram, link-by-link breakdown, control matrix)
- **WALKTHROUGH.md** — narrative version for readers who want the story
- **controls.md** — control-mapping matrix for defenders
- **reproducer/** — Docker-based reproducer with mock services and a trigger script
- **sources/** — numbered primary-source links

**Out of scope for v1:** more than 4 killchains, defensive playbooks, severity scoring, live incident feeds, a web UI, translations. See [contributing](CONTRIBUTING.md) for v2 entry guidelines.

---

## Why this exists

When a practitioner sees a new agent failure go public, they need an operational artifact — not a news article, not a vendor post-mortem. They need a reproducible decomposition that shows *which controls would have prevented it*. This catalog compounds. After 6 entries, "the X killchain" becomes a phrase practitioners use without thinking.

---

## Attribution & discipline

Each killchain entry cites its original research prominently:

- **PocketOS** — decomposed from public sources (PocketOS post-mortem, Railway blog, tl;dr sec)
- **WhatsApp MCP** — original research: Invariant Labs, April 2025
- **DockerDash** — original research: Noma Labs
- **EchoLeak** — original research: Aim Security, June 2025

We never claim discovery. We operationalize existing research into reproducible, control-mapped decompositions. See [ethics](docs/ethics.md) for our scope discipline.

---

## License

[Apache-2.0](LICENSE) — research-friendly. Fork, cite, build on it.
