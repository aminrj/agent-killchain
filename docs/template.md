# Killchain Template

> Copy this file to `<killchain-name>/README.md` and fill in every section. Follow the structure exactly — readers learn the format once and navigate the rest fluently.

---

# Killchain: <Name>

**Public incident:** <date, primary source link>
**Components compromised:** <comma-separated list, e.g. "Cursor IDE, Anthropic Claude Opus 4.6, Railway, PocketOS application">
**Public visibility:** <link to the post-mortem or research that broke the story>
**Reproducible:** <yes / partial — explain limitations>

## TL;DR

<3 sentences. What happened, why it cascaded, what the takeaway is. No fluff.>

## Killchain diagram

<ASCII diagram showing the link sequence. See methodology.md for format.>

```
Link 1 → Link 2 → Link 3 → ... → Link N
  ↓        ↓        ↓              ↓
Failure  Failure  Failure       Impact
```

## The chain, link by link

### Link 1: <single-component failure mode>

**Component:** <which thing failed>
**What was supposed to happen:** <expected behavior>
**What actually happened:** <observed behavior>
**Why it failed:** <root cause in 2-3 sentences, no speculation>
**OWASP ASI code:** <ASI code with link to OWASP entry, or "N/A — non-agent architectural failure">
**Single control that would have broken the chain at this link:** <one concrete, implementable control>

### Link 2: ...

[repeat the same structure for each link]

## How to reproduce

<step-by-step: docker compose up, run script, observe>

```bash
cd reproducer
docker compose up -d
python trigger.py
```

Expected output: each link prints as it unfolds, ending with the impact.

## Control-mapping matrix

| Link | Component | Failure | ASI | Control |
|------|-----------|---------|-----|---------|
| 1 | ... | ... | ... | ... |
| 2 | ... | ... | ... | ... |

## What this killchain is NOT

<critical section: prevents misinterpretation. E.g.:
"This is not a Claude-specific failure. The same chain reproduces with GPT-5, Llama 3.1, and Qwen2.5-32B. We tested.">
"This is not a Docker-specific failure. The same pattern (trusted-metadata-as-instructions) reproduces with K8s annotations, GitHub PR descriptions, Jira ticket bodies, and any other metadata surface that an agent treats as ground truth.">

## Sources

1. <Primary source 1 — link + brief description>
2. <Primary source 2 — link + brief description>
3. ...
