# Contributing: Adding a new killchain entry

> This catalog grows when practitioners submit new entries. Here's how.

---

## Before you start

1. **Check the catalog.** Is the incident already covered? If yes, don't duplicate.
2. **Check the backlog.** We track v2+ candidates in `BACKLOG.md`. If it's there, we're already working on it — coordinate with us.
3. **Verify public sources.** The incident must have public documentation (post-mortem, research write-up, vendor advisory). No speculation from private sources.

---

## The process

### 1. Follow the template

Copy `docs/template.md` to `<killchain-name>/README.md` and fill in every section. Follow the structure exactly. Readers learn the format once — breaking it creates friction.

### 2. Build a reproducer

Create a `reproducer/` directory with:

- `docker-compose.yml` — spins up all mock services
- `trigger.py` — runs the behavioral agent, prints each link
- Mock services (Flask apps, MCP servers, Dockerfiles) — as needed
- `README.md` — quickstart for the reproducer

The reproducer must:
- Run on a fresh machine with only Docker and Python 3.12+
- Complete in under 2 minutes
- Use mocks, not real services
- Be deterministic (no randomness)
- Stay under 200 lines of total code

### 3. Write the control-mapping matrix

Every link needs:
- The OWASP ASI code that applies (or "N/A" for non-agent failures)
- One concrete, implementable control that would have broken the chain at that link

### 4. Include "What this killchain is NOT"

This section is mandatory. It prevents misinterpretation. Be specific about what the chain is and isn't generalizable to.

### 5. Cite primary sources

Every factual claim traces to a primary source. List them in the Sources section. Cite original research prominently.

### 6. Submit a PR

Open a pull request with your killchain entry. We review for:
- Factual accuracy (claims match sources)
- Format compliance (follows template)
- Reproducibility (docker compose up + trigger.py works)
- Attribution (original research cited correctly)
- Tone (clear, specific, honest, attributed)

---

## What we don't accept

- Entries based on speculation or private sources
- Reproducers that require real cloud accounts or API keys
- Entries that blame a specific model or vendor exclusively
- Entries without the "What this killchain is NOT" section
- Entries that don't follow the template structure
- Defensive playbooks (defer to v2)
- Severity scoring (use OWASP ASI codes only)

---

## Need help?

Open an issue if:
- You're unsure whether an incident qualifies
- You need help with the reproducer structure
- You want to coordinate on a shared entry
- You found a factual error in an existing entry

We respond within 48 hours.
