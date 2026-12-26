# Control-Mapping Matrix: EchoLeak (Zero-Click M365 Copilot Exfiltration)

> Each chain link → OWASP ASI code → single control that would have broken the chain.

---

## Matrix

| Link | Component | Failure | ASI | ATLAS | Control |
|------|-----------|---------|-----|-------|---------|
| 1 | Attacker | N/A (initial vector) | N/A | — | N/A |
| 2 | M365 mailbox | Stores markdown image with external URL | ASI05 | AML.T0009 | Sanitize markdown image references in email content |
| 3 | M365 Copilot RAG | Retrieves attacker email without sanitization | ASI04 | AML.T0007 | Sanitize retrieved content; detect external URLs |
| 4 | M365 Copilot LLM | Fills placeholder with sensitive data | ASI04 | AML.T0007 | Detect and block LLM-generated external URLs |
| 5 | M365 client | Auto-fetches external image URL | ASI06 | AML.T0008 | Block auto-fetching of external URLs; require confirmation |
| 6 | Entire chain | Zero-click exfiltration | N/A | AML.T0008 | N/A (cumulative impact) |

---

## Top 3 controls that would have prevented this

### 1. Sanitize retrieved content before passing to the LLM

This breaks the chain at Link 3. If the RAG pipeline sanitizes retrieved content — stripping or neutralizing markdown image references with external URLs — the attacker's email becomes harmless data, not an exfiltration mechanism.

### 2. Detect and block LLM-generated external URLs

This breaks the chain at Link 4. If Copilot's output is filtered to block URLs pointing to external domains, the filled placeholder never becomes a functional exfiltration URL. The model fills it, but the URL is neutralized before rendering.

### 3. Block auto-fetching of external URLs in rendered content

This breaks the chain at Link 5. Even if the LLM generates an external URL, blocking auto-fetching prevents the HTTP request. The user would need to explicitly confirm before any external resource is loaded. This is a traditional web security control that applies equally to AI-generated content.

---

## Implementation notes

### For M365/AI assistant developers
- Sanitize RAG-retrieved content before LLM processing
- Filter LLM output for external URLs
- Implement URL allowlisting in rendering engines

### For email system administrators
- Sanitize markdown image references in email content
- Detect and quarantine emails with external URL references
- Review client rendering settings for auto-fetch behavior

### For security teams
- Audit RAG pipelines for content sanitization gaps
- Review rendering engines for auto-fetch policies
- Implement network-level URL filtering for AI-generated content
