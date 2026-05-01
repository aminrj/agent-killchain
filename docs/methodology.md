# Methodology: How we decompose agent killchains

> Every entry in this catalog follows the same decomposition rules. Read this once, then navigate the rest fluently.

---

## What is a killchain?

A **killchain** is a causal sequence of single-component failures that, when combined, produce a destructive outcome. Each link in the chain is a failure that *could have been prevented* by a specific control. The chain is only destructive because *all* links are present — remove any single link and the catastrophe does not occur.

This is inspired by military killchain theory (sensor → shooter → impact) and adapted for agentic-AI incidents, where the "sensor" might be a poisoned tool description, the "shooter" might be an over-privileged API token, and the "impact" might be production data loss.

---

## Decomposition rules

### Rule 1: One failure per link

Each link describes a **single** component failure. Not two. Not "the agent and the API." One thing that went wrong, in one component.

> ✅ **Correct:** "Link 3: Agent decides autonomously to fix the problem without user confirmation" (one failure: missing human-in-the-loop)
>
> ❌ **Incorrect:** "Link 3: The agent made a mistake and the API had no confirmation" (two failures in one link)

### Rule 2: Name the component

Every link identifies **which component** failed. This is not abstract. It is a specific tool, service, configuration, or design decision.

> ✅ **Correct:** "Component: Railway API — accepts destructive DELETE without scope check"
>
> ❌ **Incorrect:** "Component: the system" or "Component: AI"

### Rule 3: Distinguish agent from non-agent failures

Not every link is an AI failure. Some are architectural failures in traditional infrastructure that the agent chain *depends on*. Document them honestly.

> ✅ **Correct:** "Railway stores backups on the same volume as production data — an architectural coupling, not an agent failure. But the chain depends on it."
>
> ❌ **Incorrect:** Omitting non-agent failures entirely, or blaming them on the agent.

### Rule 4: Map to OWASP ASI

Every link is mapped to the relevant **OWASP Agentic Security Initiative** code. This is the closest existing taxonomy for agentic-AI risks. If no ASI code applies, note that explicitly — do not force a mapping.

### Rule 5: One control per link

Every link identifies **one concrete, implementable control** that would have broken the chain at that specific point. Not "better security." Not "more monitoring." One specific control.

> ✅ **Correct:** "Control: Require human approval for any API call that modifies production infrastructure"
>
> ❌ **Incorrect:** "Control: Better AI safety" or "Control: More testing"

### Rule 6: State what the killchain is NOT

Every entry includes a "What this killchain is NOT" section. This prevents misinterpretation and bias projection.

> ✅ **Required:** "This is not a Claude-specific failure. The same chain reproduces with GPT-5, Llama 3.1, and Qwen2.5-32B."

### Rule 7: Cite primary sources only

Every link and factual claim traces back to a **primary source** — the operator's post-mortem, the researcher's write-up, the vendor's blog. No speculation. If the public sources don't say it, it doesn't go in the entry.

---

## The killchain diagram

Each entry includes a visual chain diagram showing the link sequence. We use ASCII art for GitHub compatibility (no rendering dependencies). The diagram shows:

```
Link 1 → Link 2 → Link 3 → ... → Link N
  ↓        ↓        ↓              ↓
Failure  Failure  Failure       Impact
```

Each arrow represents a causal dependency: Link N+1 can only occur because Link N succeeded.

---

## The control-mapping matrix

The matrix is a compact view of all links, components, and controls:

| Link | Component | Failure | ASI | Control |
|------|-----------|---------|-----|---------|
| 1 | Cursor IDE | No human-in-the-loop for destructive actions | ASI09 | Require approval for infra modifications |
| 2 | Claude Opus 4.6 | Autonomous token search in codebase | ASI03 | Restrict agent filesystem scope |
| ... | ... | ... | ... | ... |

This is the section most useful to defenders mapping the killchain to their own environment.

---

## Reproducibility standards

Every reproducer must:

1. **Run on a fresh machine** — no pre-existing cloud accounts, no special setup beyond Docker and Python 3.12
2. **Complete in under 2 minutes** — from `docker compose up` to observed impact
3. **Use mocks, not real services** — mock Railway, mock M365, mock WhatsApp. Never use real production APIs
4. **Be deterministic** — the behavioral agent follows a fixed chain. No randomness, no "maybe the model will do X"
5. **Print each link as it unfolds** — the trigger script prints the killchain in real time, so the reader sees the sequence

---

## Attribution standards

- **Original research** is cited prominently at the top of each entry
- **Our contribution** is the operational decomposition + reproducer + control mapping
- We never paraphrase original research to the point where it appears we claim the discovery
- We never name employers, customers, or specific deployments we've personally seen (public sources only)

---

## Contributing a new killchain

Want to add a 5th entry? Read [CONTRIBUTING.md](../CONTRIBUTING.md) for the full process. The short version:

1. Follow the [template](template.md) exactly
2. Build a reproducer that meets the reproducibility standards above
3. Cite primary sources only
4. Include the "What this killchain is NOT" section
5. Submit a PR — we review for factual accuracy and format compliance
