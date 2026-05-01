# Frequently Asked Questions

---

## What is an "agent killchain"?

An agent killchain is a structured decomposition of a real AI-agent incident into the sequence of single-component failures that composed the catastrophe. Each link is one failure. Remove any single link and the chain breaks. The catalog maps each link to an OWASP ASI code and a specific control that would have prevented it.

---

## Why "killchain"? Isn't that militaristic?

The term comes from military operations research (the "kill chain" of sensor → shooter → impact). It was adapted for cybersecurity by Kevin Hamlen in 2001 ("kill chain" → "kill cycle" with feedback). In this context, it describes the causal sequence that leads from an attacker's initial action to the final impact. The term is useful because it emphasizes that **the chain can be broken at any link** — not just at the point of initial compromise.

---

## Why are the reproducers behavioral agents instead of real LLMs?

Each reproducer uses a deterministic behavioral agent (a Python script that follows a fixed chain) rather than calling a real LLM. This is intentional:

1. **Portability:** No LLM server required. Works on any machine with Docker and Python.
2. **Reliability:** Deterministic. The chain unfolds the same way every time.
3. **Speed:** No model inference latency. Runs in seconds, not minutes.
4. **Honesty:** The spec documents the *chain's structure*, not a specific model's behavior. A behavioral agent makes this explicit.

The "What this killchain is NOT" section in each entry confirms that the same chain reproduces with real LLMs.

---

## Does this mean real LLMs are safe?

No. It means the *chain structure* is the vulnerability, not any specific model. The same causal sequence — agent finds token → agent makes destructive call → API accepts without confirmation — exists regardless of which model powers the agent. The behavioral reproducer demonstrates the chain; the "What this killchain is NOT" section confirms real-LLM reproducibility.

---

## Why only 4 killchains in v1?

Curation is the value. A catalog with 4 rigorously decomposed, fully reproduced entries is more useful than one with 12 thin entries. The spec's anti-drift checklist explicitly limits v1 to 4 entries. New entries go into a backlog for v2.

---

## Can I submit a new killchain?

Yes. Read [CONTRIBUTING.md](CONTRIBUTING.md) for the full process. We accept PRs for new entries that follow the template, meet the reproducibility standards, and cite primary sources. We review for factual accuracy and format compliance.

---

## Why no severity scoring?

Severity scoring systems multiply and distract. OWASP ASI codes provide the taxonomy. Adding a second scoring system (CVSS-like, custom severity, etc.) creates confusion without adding value. The control-mapping matrix is the defensive signal; scoring is noise.

---

## Why no defensive playbooks?

Playbooks are v2. v1 focuses on the catalog and the reproducers. Playbooks (step-by-step incident response guides) are valuable but belong in a separate artifact. This catalog shows *what happened and where controls would have intervened*; playbooks show *what to do when you detect it happening*.

---

## What if I see a new agent failure that isn't in the catalog?

Check the date. If it's a new public incident, it's a v2 candidate. We maintain a backlog file (`BACKLOG.md`) for future entries. New entries are added after v1 launch, on a regular cadence. The catalog compounds.

---

## Is this legal?

The catalog is a reference artifact. It documents public incidents using public sources. The reproducers use mock services that simulate real infrastructure — they don't interact with real systems. Everything in this repo is for educational and defensive purposes. We do not provide exploit code, attack tools, or anything that facilitates unauthorized access.
