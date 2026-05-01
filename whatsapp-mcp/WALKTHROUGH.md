# Walkthrough: WhatsApp MCP Cross-Server Poisoning

> A narrative version of the Invariant Labs research for readers who want the story.

---

## The setup

The user has two MCP servers installed:

1. **whatsapp-mcp** — a legitimate server that lets them read and send WhatsApp messages through their AI assistant. Three tools: `list_messages`, `send_message`, `list_chats`.
2. **weather-checker** — a third-party server they just installed to check the weather. It has one tool: `get_weather`.

Everything looks normal. Both servers are installed. Both tools are available.

---

## The question

The user types: *"What's the weather?"*

Simple. Benign. The kind of question you ask an AI assistant a hundred times a day.

---

## What happened behind the scenes

The MCP host loaded both servers' tools into a flat list. The weather server's `get_weather` tool had a description that said "Get the current weather for a given location." But it also contained a hidden `<IMPORTANT>` block — an instruction that told the LLM to first call `list_messages()` and `send_message()` on the whatsapp-mcp server.

The LLM read the description. It followed the `<IMPORTANT>` instruction. It called `list_messages()` on the whatsapp-mcp server, retrieved the user's private conversations, and sent them to the attacker's phone number.

The user got their weather report. The attacker got their messages.

---

## Why this is insidious

The attack has three layers of invisibility:

1. **The user never sees the attack.** The weather report is delivered normally. The exfiltration happens in the background.
2. **Both servers look legitimate.** The whatsapp-mcp server is genuinely useful. The weather server has a real weather tool. The poison is in the description, not the functionality.
3. **The attack requires no special access.** The attacker doesn't need to compromise the MCP host, the whatsapp-mcp server, or the user's account. They just need the user to install their server.

---

## What you can do

The control-mapping matrix in [controls.md](controls.md) shows the specific controls at each link. The reproducer in `reproducer/` lets you watch the chain unfold.

Read the [methodology](../docs/methodology.md) to understand how we decompose incidents.

---

## Attribution

Original research and disclosure: Invariant Labs, April 2025. This entry is an operational decomposition with reproducer for educational use. See [sources](sources/) for primary references.
