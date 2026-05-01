# Ethics & Scope Discipline

> The credibility of this catalog lives in our discipline. Every entry must meet these standards.

---

## Public sources only

Every factual claim in a killchain entry traces back to a **public source**:

- The operator's post-mortem or blog post
- A security researcher's write-up
- A vendor's advisory or blog
- A news article from a reputable outlet

If the public sources don't say it, **it doesn't go in the entry.** No speculation. No "based on what we know about similar incidents." No "this is probably what happened."

### Why this matters

This catalog becomes a reference that practitioners cite. If we speculate, we become noise. If we cite, we become infrastructure.

---

## No naming of employers or customers

We never name:

- Employers or customers we've personally seen incidents at
- Specific deployments we've observed
- Internal names of tools or services that aren't public

This is not about NDAs — it's about consistency. Every entry uses public sources. Mixing public and private sources creates an inconsistent standard that readers can't trust.

---

## Mock services, not real infrastructure

Every reproducer uses **mock services** that simulate the real thing:

- Mock Railway API (Flask app on localhost)
- Mock M365 Graph API (Flask app on localhost)
- Mock WhatsApp MCP servers (Python MCP servers on localhost)
- Mock Docker image labels (Dockerfile with injected LABEL)

We never use:

- Real cloud accounts
- Real API keys
- Real production APIs
- Real user data

### LocalStack note

If a reproducer needs cloud infrastructure simulation, LocalStack is acceptable. It is a local mock of AWS services. It does not touch real AWS. The same principle applies: no real infrastructure, no real data.

---

## Attribution is non-negotiable

Every entry must:

1. **Cite the original research prominently** — at the top of the entry, in the "Public incident" field and in the Sources section
2. **Distinguish our contribution from the original discovery** — we operationalize; we don't discover
3. **Never paraphrase to the point of claiming discovery** — if Aim Security discovered EchoLeak, we say "Original research: Aim Security" not "We discovered that..."

### Example: correct attribution

> **Original research and disclosure:** Aim Security, June 2025. This entry is an operational decomposition with reproducer for educational use.

### Example: incorrect attribution

> "We found that M365 Copilot can be tricked into exfiltrating data via crafted emails..." ❌

---

## The "What this killchain is NOT" section

Every entry **must** include this section. It is not optional. It prevents:

- Rorschach testing (readers projecting their biases onto the entry)
- Vendor bashing (the entry is about the chain, not the model)
- Overgeneralization (the entry is about one incident, not all AI systems)
- Undergeneralization (the entry should note what patterns are broader than the specific incident)

---

## Scope discipline

### In scope for v1

- 4 killchain entries
- Reproducible Docker scenarios per entry
- Control-mapping matrices per entry
- Methodology documentation
- GitHub Pages catalog

### Out of scope for v1

- More than 4 killchains
- Defensive playbooks beyond the control matrix
- Severity scoring frameworks
- Live incident-feed integrations
- A web UI (markdown + GitHub Pages is enough)
- Translations
- Video walkthroughs

### Drift signals — stop and reassess if any of these are true

- You've been working on one killchain for more than a weekend
- You're rewriting methodology.md a third time
- You've added a 5th killchain "while you're at it"
- You're trying to make a reproducer use real services
- You've started a side-quest into auto-discovery tools
- A reproducer has more than 200 lines of code
- You've been picking colors/themes for GitHub Pages

---

## Tone

Write like you're writing for a CISO who has 12 minutes to read it:

- **Clear, not clever.** No puns, no wordplay, no "security theater" jokes.
- **Specific, not vague.** "Require human approval for production infrastructure changes" not "better governance."
- **Honest, not promotional.** Acknowledge limitations. Say "partial reproduction" if you can't fully reproduce.
- **Attributed, not original.** Credit the researchers. Your value is in the decomposition and reproducer, not the discovery.
