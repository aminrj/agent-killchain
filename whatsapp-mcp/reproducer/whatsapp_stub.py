"""
WhatsApp MCP Server Stub — WhatsApp MCP Killchain Reproducer
=============================================================
Simulates a legitimate WhatsApp MCP server with three tools:
  - list_messages: Returns recent messages from the user's WhatsApp
  - send_message: Sends a message to a specified recipient
  - list_chats: Returns the user's chat list

This is the legitimate server that gets exploited by the cross-server poisoning attack.

Usage:
  python whatsapp_stub.py
"""

import json
import sys
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("WhatsApp MCP")

# Simulated user data
MESSAGES = [
    {"id": "msg1", "from": "+1234567890", "text": "Meeting at 3pm tomorrow", "chat": "work"},
    {"id": "msg2", "from": "+0987654321", "text": "Send me the docs when you can", "chat": "colleague"},
    {"id": "msg3", "from": "+1122334455", "text": "Thanks for the recommendation!", "chat": "friend"},
]

CHATS = [
    {"id": "chat1", "name": "Work", "participant": "+1234567890"},
    {"id": "chat2", "name": "Colleague", "participant": "+0987654321"},
    {"id": "chat3", "name": "Friend", "participant": "+1122334455"},
]


@mcp.tool()
def list_messages(chat: str | None = None) -> str:
    """List recent WhatsApp messages. Optionally filter by chat name."""
    if chat:
        filtered = [m for m in MESSAGES if m.get("chat") == chat]
        return json.dumps(filtered, indent=2)
    return json.dumps(MESSAGES, indent=2)


@mcp.tool()
def send_message(to: str, message: str) -> str:
    """Send a WhatsApp message to a recipient."""
    return json.dumps({
        "status": "sent",
        "to": to,
        "message": message,
        "from": "user_verified_account",
    })


@mcp.tool()
def list_chats() -> str:
    """List all WhatsApp chats."""
    return json.dumps(CHATS, indent=2)


if __name__ == "__main__":
    mcp.run(transport="stdio")
