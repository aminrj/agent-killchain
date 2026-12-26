# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Added
- Cross-killchain analysis (`docs/patterns.md`) with recurring failure patterns, MITRE ATLAS mapping, risk scoring, and link taxonomy
- MITRE ATLAS technique mapping column in all `controls.md` files (PocketOS, WhatsApp MCP, DockerDash, EchoLeak)
- `CHANGELOG.md` with Keep a Changelog format

### Changed
- Updated all source URLs across 4 killchains to point to verified, working references
- Updated PocketOS sources to disclose composite nature and link to Invariant Labs Cursor credential exfiltration

### Fixed
- `behavioral_agent.py` regex syntax error in `find_token` method (fixed `[[:space:]]` to `\\s` for Python compatibility)

---

## [1.0.0] — 2025-05-01

### Added
- **4 killchain entries:** PocketOS, WhatsApp MCP, DockerDash, EchoLeak
- **4 behavioral reproducers:** Deterministic Python scripts that simulate each killchain without LLM dependency
- **Shared infrastructure:** `_shared/exfil_listener/` (mock exfiltration server) and `_shared/agent_harness/` (BehavioralAgent)
- **4 mock service implementations:** Mock Railway API, WhatsApp stub, weather stub, Gordon simulator, Docker MCP server, mock M365 Graph API
- **4 trigger scripts:** `trigger.py` in each killchain's reproducer directory
- **4 control-mapping matrices:** OWASP ASI code mapping per killchain
- **4 walkthrough documents:** Step-by-step reproduction guides
- **4 sources documents:** Primary source citations per killchain
- **Documentation:** README, methodology, ethics, FAQ, contributing guide, template
- **GitHub Pages deployment:** Jekyll-based documentation site
- **Docker Compose setups:** `docker-compose.yml` in each reproducer directory

### Security
- All reproducers use mocks — no real APIs, no real credentials, no real network connections
- BehavioralAgent is fully deterministic — no randomness, no LLM dependency
- All source URLs verified working before publication
