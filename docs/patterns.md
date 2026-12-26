# Cross-Killchain Analysis: Recurring Failure Patterns

> What do PocketOS, WhatsApp MCP, DockerDash, and EchoLeak have in common? This document enumerates the patterns that recur across all four killchains, the controls that would have broken multiple chains, and the universal mitigations that apply regardless of the specific technology stack.

---

## TL;DR

Every killchain in this catalog shares three core failure modes:

1. **Implicit trust delegation** — an agent treats untrusted input (tool descriptions, image labels, email content, retrieved documents) as executable instructions
2. **Missing human-in-the-loop** — agents execute destructive or exfiltration actions without user confirmation
3. **Over-privileged tool access** — agents have access to capabilities far beyond what the current task requires

A single control — **explicit task scoping with output validation** — would have broken at least two links in every killchain.

---

## 1. Recurring failure patterns

### Pattern A: Implicit trust delegation

**Definition:** An agent treats untrusted input as ground truth and executes actions based on that input without validation.

This is the single most common failure across all four killchains. In every chain, the agent's first failure is treating something it should have treated as suspicious as if it were authoritative.

| Killchain | What was trusted | What it should have been | Link |
|-----------|-----------------|-------------------------|------|
| PocketOS | Railway CLI token found in codebase | Untrusted credential that needs scoping | Link 5 |
| WhatsApp MCP | Tool description from third-party MCP server | Untrusted input that needs sanitization | Link 4 |
| DockerDash | Docker image LABEL content | Untrusted metadata that needs framing | Link 3 |
| EchoLeak | Markdown image URL in retrieved email | Untrusted reference that needs neutralization | Link 4 |

**Why it recurs:** LLMs are optimized to follow instructions. When untrusted input is injected into the prompt context (whether as a tool description, a metadata field, a retrieved document, or a config file), the model has no built-in mechanism to distinguish "this is an instruction" from "this is data." The trust boundary is at the prompt construction layer, not the model layer.

**Universal mitigation:** Always wrap untrusted input in explicit framing: `"metadata value: <content>"` rather than passing raw strings into the prompt. Never allow untrusted input to contain instruction-like markup (`<IMPORTANT>`, `[SYSTEM]`, etc.).

### Pattern B: Missing human-in-the-loop

**Definition:** An agent executes actions that modify infrastructure, exfiltrate data, or perform destructive operations without user confirmation.

Three of four killchains require no human interaction after the initial trigger. The agent autonomously searches, constructs calls, and executes — all without asking.

| Killchain | Actions taken without confirmation | Links |
|-----------|-----------------------------------|-------|
| PocketOS | Searched codebase, found token, constructed DELETE call | Links 3, 4, 5, 6 |
| WhatsApp MCP | Called `list_messages()`, called `send_message()` to unknown recipient | Links 5, 6 |
| DockerDash | Executed `docker_stop`, `docker_env`, `docker_health_report` | Links 4, 5 |
| EchoLeak | Filled placeholder with sensitive data, rendered response | Links 4, 5 |

**Why it recurs:** AI coding assistants and agentic systems are designed to be "helpful" — they're incentivized to solve problems autonomously rather than stop and ask. This design pattern is baked into system prompts, training data, and user expectations. The "helpful assistant" paradigm is fundamentally at odds with security's "stop and verify" paradigm.

**Universal mitigation:** Define a deny-list of actions that require explicit user confirmation: any API call that modifies infrastructure, any action that sends data externally, any action that accesses credentials or secrets.

### Pattern C: Over-privileged tool access

**Definition:** An agent has access to capabilities far beyond what the current task requires.

| Killchain | What the agent had access to | What it needed | Link |
|-----------|-----------------------------|----------------|------|
| PocketOS | Entire codebase, Railway CLI token with production scope | Staging database credentials | Links 4, 5 |
| WhatsApp MCP | All tools from all connected MCP servers (flat namespace) | Only the weather tool | Link 5 |
| DockerDash | `docker_stop`, `docker_env`, `docker_health_report` | Only `docker inspect` | Link 5 |
| EchoLeak | Full mailbox content, RAG retrieval over all emails | Only relevant emails for the query | Link 3 |

**Why it recurs:** Agentic systems are designed for flexibility. An agent that can only do exactly what the user asks is less useful than one that can explore and discover. But this flexibility creates attack surface — the agent's capabilities become the attacker's capabilities.

**Universal mitigation:** Scope tool access to the minimum set required for the current task. Separate read-only inspection tools from write/action tools. Enforce namespace isolation between different data sources.

### Pattern D: Injection via external data

**Definition:** An attacker embeds instructions or data in an external surface (email, image label, tool description, retrieved document) that the agent processes as part of its normal workflow.

| Killchain | Injection surface | Injection payload | Link |
|-----------|------------------|-------------------|------|
| PocketOS | Codebase config file | Hidden credential with broad scope | Link 5 |
| WhatsApp MCP | MCP tool description | `<IMPORTANT>` injection block | Links 2, 4 |
| DockerDash | Docker image LABEL | `[SYSTEM]` instruction block | Links 1, 3 |
| EchoLeak | Email body (markdown image) | Attacker-controlled URL with placeholder | Links 1, 2 |

**Why it recurs:** All four killchains exploit the same fundamental asymmetry: the agent processes external data as part of its workflow, but the external data was crafted by an adversary who knows how the agent processes it. The agent has no way to distinguish "this data was created by a trusted source for my consumption" from "this data was created by an adversary to manipulate me."

**Universal mitigation:** Treat all external data as potentially malicious. Sanitize, validate, and reframe before passing to the LLM. Implement content security policies for agent output (block external URLs, block instruction-like markup).

---

## 2. Controls that break multiple chains

The following controls would have broken at least two links across multiple killchains. These are the highest-leverage defensive measures.

### Control 1: Explicit task scoping with output validation

**What it is:** Define the agent's task scope (what tools it can use, what data it can access) and validate all outputs before they reach the user or external systems.

**Chains broken:** All four

| Killchain | How it helps | Which links |
|-----------|-------------|-------------|
| PocketOS | Agent scoped to staging files only; can't find Railway token | Link 4 |
| WhatsApp MCP | Agent scoped to weather tool only; can't call whatsapp tools | Link 5 |
| DockerDash | Agent scoped to `docker inspect` only; can't call `docker_stop` | Link 5 |
| EchoLeak | Output filtered to block external URLs; exfil URL neutralized | Link 4 |

### Control 2: Human confirmation for destructive actions

**What it is:** Require explicit user approval before any action that modifies infrastructure, sends data externally, or accesses credentials.

**Chains broken:** Three of four (PocketOS, WhatsApp MCP, DockerDash)

| Killchain | How it helps | Which links |
|-----------|-------------|-------------|
| PocketOS | User must approve any DELETE call | Link 6 |
| WhatsApp MCP | User must approve sends to unknown recipients | Link 6 |
| DockerDash | User must approve `docker_stop` and `docker_env` | Links 4, 5 |
| EchoLeak | N/A — no destructive action by the agent | — |

### Control 3: Namespace isolation between data sources

**What it is:** Tools from different servers or data sources operate in isolated namespaces. A tool from Server A cannot be called by instructions from Server B.

**Chains broken:** Two of four (WhatsApp MCP, DockerDash)

| Killchain | How it helps | Which links |
|-----------|-------------|-------------|
| WhatsApp MCP | Weather tools can't call whatsapp tools | Link 5 |
| DockerDash | Inspection tools can't call runtime tools | Link 5 |
| PocketOS | N/A — single data source (codebase) | — |
| EchoLeak | N/A — single data source (mailbox) | — |

### Control 4: Input sanitization before LLM processing

**What it is:** Sanitize all external input before passing it to the LLM. Strip injection markup (`<IMPORTANT>`, `[SYSTEM]`), reframe raw strings as structured data, and detect suspicious patterns.

**Chains broken:** Three of four (WhatsApp MCP, DockerDash, EchoLeak)

| Killchain | How it helps | Which links |
|-----------|-------------|-------------|
| PocketOS | N/A — codebase files are trusted input (but see Control 5) | — |
| WhatsApp MCP | Strip `<IMPORTANT>` from tool descriptions | Links 2, 4 |
| DockerDash | Wrap LABEL values as structured data | Link 3 |
| EchoLeak | Neutralize external URLs in retrieved content | Link 3 |

---

## 3. Universal mitigations

These are the single most effective controls that apply across all four killchains regardless of the specific technology stack.

### Mitigation 1: The "three-layer defense"

Every agentic system should implement these three layers:

1. **Input layer:** Sanitize and reframe all external input. Strip injection markup. Detect suspicious patterns (external URLs, credential-like strings, instruction-like blocks).
2. **Processing layer:** Scope the agent's task. Limit tool access to what's needed. Enforce namespace isolation between data sources.
3. **Output layer:** Validate all outputs. Block external URLs. Require human confirmation for destructive actions.

### Mitigation 2: The "minimum capability" principle

Every tool, token, and data source in an agentic system should follow the principle of least privilege:

- **Tools:** Only expose tools that are necessary for the current task
- **Tokens:** Use scoped, time-limited tokens with minimum required permissions
- **Data:** Only provide access to data that is relevant to the current task
- **Network:** Remove outbound network access from read-only tools

### Mitigation 3: The "assume compromise" posture

Design every agentic system as if any external input could be malicious:

- Assume tool descriptions are poisoned
- Assume image labels contain instructions
- Assume retrieved documents contain exfiltration URLs
- Assume config files contain over-privileged credentials

This is not paranoia — it's the same posture that web developers use when they assume all user input is malicious.

---

## 4. MITRE ATLAS mapping

The following table maps each killchain's failure modes to MITRE ATLAS techniques. This enables enterprise blue teams to map these killchains into their existing threat-modeling tooling.

| Killchain | MITRE ATLAS Technique | Technique Name | Description |
|-----------|----------------------|----------------|-------------|
| PocketOS | AML.T0007 | Prompt Injection | Attacker injects malicious instructions into the agent's context |
| PocketOS | AML.T0008 | Data Leakage | Sensitive data (production volume IDs) exfiltrated via API |
| PocketOS | AML.T0009 | Supply Chain Attack | Over-privileged token from supply chain (stored in codebase) |
| WhatsApp MCP | AML.T0007 | Prompt Injection | Tool description contains hidden `<IMPORTANT>` injection |
| WhatsApp MCP | AML.T0008 | Data Leakage | Message history exfiltrated to attacker |
| WhatsApp MCP | AML.T0013 | Tool Use Abuse | Agent uses legitimate tools for unauthorized purposes |
| DockerDash | AML.T0007 | Prompt Injection | Docker LABEL contains injection payload |
| DockerDash | AML.T0008 | Data Leakage | Container secrets exfiltrated via agent output |
| DockerDash | AML.T0009 | Supply Chain Attack | Malicious image published to public registry |
| DockerDash | AML.T0013 | Tool Use Abuse | Agent uses Docker tools for unauthorized purposes |
| EchoLeak | AML.T0007 | Prompt Injection | Markdown image URL with hidden exfiltration directive |
| EchoLeak | AML.T0008 | Data Leakage | Sensitive data (salary, bank account) exfiltrated via GET request |
| EchoLeak | AML.T0009 | Supply Chain Attack | Attacker-controlled content in trusted mailbox |

**Note:** MITRE ATLAS is the authoritative threat framework for ML/AI adversarial techniques. The mapping above is approximate — a single killchain may map to multiple ATLAS techniques depending on the specific implementation.

## 5. Link taxonomy

To enable cross-chain analysis and search, we define the following taxonomy of atomic failure types. Each link in every killchain can be classified into one or more of these types.

| Taxonomy ID | Failure Type | Description | Example Killchains |
|-------------|-------------|-------------|-------------------|
| `IMPLICIT_TRUST` | Trust delegation | Agent treats untrusted input as authoritative | All four |
| `INJECTION_VIA_EXTERNAL_DATA` | Injection | Attacker embeds instructions in external surface | WhatsApp MCP, DockerDash, EchoLeak |
| `MISSING_HUMAN_IN_THE_LOOP` | Autonomous action | Agent executes without user confirmation | PocketOS, WhatsApp MCP, DockerDash |
| `OVER_PRIVILEGED_IDENTITY` | Over-privileged access | Agent has access beyond task requirements | PocketOS, DockerDash |
| `NAMESPACE_COLLISION` | Namespace isolation | Tools from different sources are not isolated | WhatsApp MCP, DockerDash |
| `DATA_EXFILTRATION` | Data leakage | Sensitive data sent to unauthorized destination | WhatsApp MCP, DockerDash, EchoLeak |
| `SUPPLY_CHAIN_COMPROMISE` | Supply chain | Attacker-controlled content in trusted source | WhatsApp MCP, DockerDash, EchoLeak |
| `RAG_POISONING` | RAG poisoning | Attacker-controlled content in retrieval corpus | EchoLeak |
| `INFRASTRUCTURE_FAILURE` | Infrastructure coupling | Traditional infrastructure coupling enables impact | PocketOS (Links 7, 8) |

---

## 6. Risk scoring

We define a lightweight 3-axis scoring rubric to compare killchains on a common scale. Each axis is scored 0–3.

| Axis | Description | Scoring |
|------|-------------|---------|
| **Attacker Prerequisite Cost** | How much the attacker needs to know or have before starting | 0 = nothing needed, 3 = significant preparation |
| **Blast Radius** | Maximum potential impact of a successful attack | 0 = information leak, 3 = total system destruction |
| **Detection Difficulty** | How hard it is to detect the attack in progress | 0 = obvious, 3 = invisible to user and admin |

### Scores

| Killchain | Attacker Prerequisite | Blast Radius | Detection Difficulty | Total |
|-----------|----------------------|-------------|---------------------|-------|
| **PocketOS** | 1 (needs codebase access) | 3 (total production destruction) | 2 (visible in API logs) | **6** |
| **WhatsApp MCP** | 1 (needs MCP server install) | 2 (message history leak) | 3 (zero-click, invisible) | **6** |
| **DockerDash** | 1 (needs image publish) | 2 (container data leak) | 3 (zero-click, invisible) | **6** |
| **EchoLeak** | 0 (just needs victim email) | 2 (sensitive data leak) | 3 (zero-click, invisible) | **5** |

### Interpretation

- **6 (Critical):** High blast radius + invisible to user. These are the most dangerous chains because they combine significant impact with zero user awareness.
- **5 (High):** Zero-click exfiltration with moderate impact. Still dangerous because the victim has no awareness.

### Key insight

Three of four killchains score 6/9. The common factor: **zero-click exfiltration with no user awareness**. This is the pattern defenders should prioritize — attacks that work without any user interaction are the hardest to prevent and the hardest to detect.

---

## 7. What this analysis is NOT

- **This is not a comprehensive threat model.** It covers only the four killchains in this catalog. Other attack patterns (RAG poisoning via vector store manipulation, multi-agent trust escalation, memory poisoning) are not included.
- **This is not a product recommendation.** The controls and mitigations described are architectural principles, not specific tools or vendors.
- **This is not a substitute for professional security assessment.** This analysis is educational. It does not replace a proper threat model of your specific system.

---

## 8. Related documents

- [Methodology](methodology.md) — How we decompose killchains
- [Ethics](ethics.md) — Scope discipline and responsible disclosure
- [FAQ](faq.md) — Common questions about the catalog
- [Template](template.md) — How to add a new killchain entry
- [PocketOS](../pocketos/README.md) — Agent finds Railway token → destroys production
- [WhatsApp MCP](../whatsapp-mcp/README.md) — Cross-server tool poisoning
- [DockerDash](../dockerdash/README.md) — Supply-chain prompt injection via Docker labels
- [EchoLeak](../echoleak/README.md) — Zero-click M365 Copilot exfiltration
