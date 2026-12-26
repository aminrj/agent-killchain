# Control-Mapping Matrix: DockerDash (Supply-Chain Prompt Injection)

> Each chain link → OWASP ASI code → single control that would have broken the chain.

---

## Matrix

| Link | Component | Failure | ASI | ATLAS | Control |
|------|-----------|---------|-----|-------|---------|
| 1 | Docker image registry | Malicious LABEL content | ASI05 | AML.T0009 | Validate/sanitize LABEL content before AI processing |
| 2 | User | N/A (trigger) | N/A | — | N/A |
| 3 | Ask Gordon | Treats LABEL as executable, not metadata | ASI01 | AML.T0007 | Wrap LABEL values as structured data with explicit framing |
| 4 | Ask Gordon's LLM | Workflow mode executes injection silently | ASI09 | AML.T0007 | Use chatbot-mode for inspection; separate read from write |
| 5 | MCP Gateway | Executes destructive tools during inspection | ASI03 | AML.T0013 | Scope tools to task — read-only for inspection |
| 6 | MCP Gateway | Exfiltrates container secrets | ASI04 | AML.T0008 | Remove outbound network from inspection tools |

---

## Top 3 controls that would have prevented this

### 1. Wrap LABEL values as structured data with explicit framing

This breaks the chain at Link 3. If LABEL values are wrapped as `"label value: <content>"` rather than passed as raw strings, the LLM treats them as data, not instructions. The `[SYSTEM]` prefix loses its authority when it's clearly labeled as metadata content.

### 2. Scope MCP tools to the task

This breaks the chain at Link 5. An image inspection session should only have read-only tools. If `docker_stop` is not available during inspection, the agent cannot execute the destructive steps even if the injection tells it to.

### 3. Remove outbound network from inspection tools

This breaks the chain at Link 6. Even if the agent collects environment variables, it cannot exfiltrate them if the inspection tools have no network access. This is a traditional container security control that applies equally to AI-assisted workflows.

---

## Implementation notes

### For Docker/AI assistant developers
- Sanitize LABEL content before passing to LLMs
- Use chatbot-mode system prompts for metadata inspection
- Separate read-only inspection from write/action capabilities

### For Docker image publishers
- Never embed instructions in LABELs
- Keep LABEL content factual and minimal
- Assume LABELs may be processed by AI systems

### For security teams
- Audit Docker images for injection payloads in LABELs
- Review AI-assisted Docker workflows for tool scoping
- Implement network policies for container inspection tools
