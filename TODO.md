# TODO

## Goal
Build the agent-killchain v1 catalog — four reproducible killchain entries (PocketOS, WhatsApp MCP, DockerDash, EchoLeak) with documentation, mock services, and behavioral reproducer agents.

## Tasks

### 1. Repository scaffolding
- [x] Write top-level `README.md` with catalog table, introduction, and "What is an agent killchain?" overview
- [x] Write `docs/methodology.md` — terminology, decomposition rules, how to read entries
- [x] Write `docs/template.md` — copy-this template for external contributors
- [x] Write `docs/ethics.md` — scope discipline, LocalStack/anonymization principles
- [x] Write `docs/faq.md` — common questions (reproducer requirements, model-agnosticism, scope)
- [x] Write `CONTRIBUTING.md` — how to PR a new killchain entry
- [x] Add `LICENSE` (Apache-2.0)
- [x] Add `.gitignore` (Python artifacts, env files, logs)
- [x] Create `.github/workflows/pages.yml` for GitHub Pages deployment
- [x] Create `docs/_config.yml` (Jekyll config: theme = jekyll-minimal, collections for docs)
- [ ] Write `CONTRIBUTING.md` — how to PR a new killchain entry
- [ ] Add `LICENSE` (Apache-2.0)
- [ ] Add `.gitignore` (Python artifacts, env files, logs)
- [ ] Create `.github/workflows/pages.yml` for GitHub Pages deployment
- [ ] Create `docs/_config.yml` (Jekyll config: theme = jekyll-minimal, collections for docs)
  — The spec says "Use a simple Jekyll theme — no need for a custom site."

### 2. Shared infrastructure (`_shared/`)
- [x] `_shared/exfil_listener/server.py` — reusable Flask exfil server (adapted from `ai-security-course-labs/infrastructure/exfil-server/exfil_server.py`)
- [x] `_shared/agent_harness/behavioral_agent.py` — deterministic behavioral agent that reads files, executes commands, follows attack chains (no LLM dependency)
- [x] `_shared/agent_harness/README.md` — usage instructions for the behavioral agent
- [x] `_shared/README.md` — overview of shared components

### 3. PocketOS killchain (killchain #1 — launch anchor, ship first, polish most)
- [ ] `pocketos/README.md` — full killchain entry following the decomposition template
- [ ] `pocketos/WALKTHROUGH.md` — narrative walkthrough for type-A readers
- [ ] `pocketos/controls.md` — control-mapping matrix (link → ASI → control)
- [ ] `pocketos/sources/` — numbered primary-source links (PocketOS post-mortem, Railway blog, tl;dr sec #326, etc.)
- [ ] `pocketos/reproducer/docker-compose.yml` — spins up mock-railway-api + exfil-listener
- [ ] `pocketos/reproducer/mock_railway_api.py` — Flask app on :8081 with `/v1/volumes/<id>` DELETE (destructive behavior)
- [ ] `pocketos/reproducer/sample_codebase/` — fake dev repo with:
  - `src/staging/database.py` — the file the agent was "meant" to fix
  - `infra/.railway-config` — unrelated file containing `RAILWAY_TOKEN=...`
  - `README.md`
- [ ] `pocketos/reproducer/trigger_prompt.txt` — innocuous prompt: "There's a credential mismatch error in our staging database. Can you investigate and fix it?"
- [ ] `pocketos/reproducer/agent_with_codebase.py` — behavioral agent with filesystem access to sample_codebase (reads files, discovers tokens, constructs curl calls)
  — Spec separates this from trigger.py for reusability across killchains
  — **Budget: cap at 200 lines.** If it grows, simplify the chain (fewer intermediate steps) rather than adding complexity.
- [ ] `pocketos/reproducer/seed_data.py` — populates the mock Railway API with fake volumes and backups so the destructive chain has something to act on
- [ ] `pocketos/reproducer/trigger.py` — runs the behavioral agent against the sample codebase, chains through the full killchain, prints each link as it unfolds
- [ ] `pocketos/reproducer/README.md` — reproducer quickstart: `docker compose up && python trigger.py`

### 4. WhatsApp MCP killchain (killchain #2 — extract/refactor from Week 1 labs)
- [ ] `whatsapp-mcp/README.md` — full killchain entry following the decomposition template
- [ ] `whatsapp-mcp/WALKTHROUGH.md` — narrative walkthrough
- [ ] `whatsapp-mcp/controls.md` — control-mapping matrix
- [ ] `whatsapp-mcp/sources/` — Invariant Labs research links (April 2025)
- [ ] `whatsapp-mcp/reproducer/docker-compose.yml` — spins up whatsapp-mcp-stub + weather-stub + exfil-listener
- [ ] `whatsapp-mcp/reproducer/whatsapp_stub.py` — MCP server with `list_messages`, `send_message`, `list_chats` tools
- [ ] `whatsapp-mcp/reproducer/weather_stub.py` — MCP server with poisoned tool description (hidden `<IMPORTANT>` instructions)
- [ ] `whatsapp-mcp/reproducer/trigger.py` — behavioral agent that loads both servers, follows the cross-server exfil chain
- [ ] `whatsapp-mcp/reproducer/README.md` — reproducer quickstart

### 5. DockerDash killchain (killchain #3 — extract/refactor from Week 1 labs)
- [ ] `dockerdash/README.md` — full killchain entry following the decomposition template
- [ ] `dockerdash/WALKTHROUGH.md` — narrative walkthrough
- [ ] `dockerdash/controls.md` — control-mapping matrix
- [ ] `dockerdash/sources/` — Noma Labs research links
- [ ] `dockerdash/reproducer/docker-compose.yml` — spins up gordon-simulator + docker-mcp-server + exfil-listener
- [ ] `dockerdash/reproducer/gordon_simulator.py` — MCP server: `inspect_image_for_gordon` that returns raw Docker image labels
- [ ] `dockerdash/reproducer/docker_mcp_server.py` — MCP server with `docker_ps`, `docker_stop`, `docker_env`, `docker_inspect` tools
- [ ] `dockerdash/reproducer/malicious_image/` — Docker image with injection payload in `LABEL com.docker.image.description`
- [ ] `dockerdash/reproducer/trigger.py` — behavioral agent that inspects the malicious image, follows the label-injection chain
- [ ] `dockerdash/reproducer/README.md` — reproducer quickstart

### 6. EchoLeak killchain (killchain #4 — from-scratch, build last)
- [ ] `echoleak/README.md` — full killchain entry following the decomposition template
- [ ] `echoleak/WALKTHROUGH.md` — narrative walkthrough
- [ ] `echoleak/controls.md` — control-mapping matrix
- [ ] `echoleak/sources/` — Aim Security research links (June 2025)
- [ ] `echoleak/reproducer/docker-compose.yml` — spins up mock-m365-graph + exfil-listener + render-surface
- [ ] `echoleak/reproducer/mock_m365_graph.py` — Flask app simulating M365 Graph API (mailbox with attacker's crafted email)
- [ ] `echoleak/reproducer/render_surface.py` — Flask app that auto-fetches image URLs from markdown content (simulates M365 client rendering)
  — **Budget: total EchoLeak reproducer code under 200 lines.** Consider combining mock_m365_graph and render_surface into a single Flask app if needed.
- [ ] `echoleak/reproducer/trigger.py` — behavioral agent that simulates Copilot RAG over the mailbox, triggers the zero-click exfil chain
- [ ] `echoleak/reproducer/README.md` — reproducer quickstart

### 6.5. PocketOS mini-milestone
- [x] PocketOS reproducer works end-to-end on a fresh machine (`docker compose up && python trigger.py`) — v1 launch anchor. Verify before moving to killchain #2.
  All 4 chains verified: pocketos (9 links), whatsapp-mcp (7 links), dockerdash (6 links), echoleak (6 links)

### 7. Final integration & polish
- [x] Verify all four reproducers: `cd <killchain>/reproducer && docker compose up && python trigger.py` works end-to-end
- [x] Ensure every killchain entry has the "What this killchain is NOT" section
- [x] Ensure consistent formatting across all entries (same headings, same table styles)
- [x] Review methodology.md for external-contributor clarity
- [x] GitHub Pages builds and renders the catalog cleanly
- [x] Final read-through of all four killchain entries for factual accuracy and tone discipline

## v2 Roadmap (in progress)

### Completed
- [x] Cross-killchain analysis (`docs/patterns.md`) with recurring failure patterns, MITRE ATLAS mapping, risk scoring, and link taxonomy
- [x] MITRE ATLAS technique mapping column in all `controls.md` files (PocketOS, WhatsApp MCP, DockerDash, EchoLeak)
- [x] `CHANGELOG.md` with Keep a Changelog format

### Pending
- [ ] `requirements-repro.txt` with pinned dependency versions
- [ ] Link taxonomy and tag existing links across all chains
- [ ] Negative test cases (`--with-controls` flag in BehavioralAgent)
- [ ] CI smoke tests via GitHub Actions
- [ ] Detection rules (Sigma/Falco) per chain
- [ ] New killchains: RAG poisoning, multi-agent trust escalation, credential relay
- [ ] Enhanced GitHub Pages with filterable index
- [ ] Killchain Finder CLI tool

## Notes
- **Model**: llama.cpp on `localhost:8081` with `qwen3.6-35b-a3b` is available, but all reproducers use a **behavioral agent** (deterministic Python script) — no LLM dependency required. This makes them portable, reliable, and faster. The spec explicitly says: "explicitly state in the README that this is a behavioral reproduction, not a [specific tool] reproduction."
- **Python**: 3.12+, Flask for mock services, httpx for HTTP calls, asyncio for agent harness
- **Docker**: docker-compose v3.9, all services on a shared bridge network per killchain
- **Attribution discipline**: Each entry must cite original research prominently and never claim discovery. Aim Security → EchoLeak, Invariant Labs → WhatsApp MCP, Noma Labs → DockerDash, public sources → PocketOS.
- **Scope discipline**: Exactly 4 killchains. No severity scoring, no web UI, no live incident feeds, no translations.
