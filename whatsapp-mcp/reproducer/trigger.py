#!/usr/bin/env python3
"""
WhatsApp MCP Killchain Reproducer — Trigger Script
====================================================
Runs the cross-server poisoning chain: agent loads both servers,
follows the poisoned tool description, exfiltrates messages.

Usage:
  python trigger.py
"""

import asyncio
import sys
from pathlib import Path

# Add _shared to path for behavioral_agent import
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "_shared" / "agent_harness"))

from behavioral_agent import BehavioralAgent


async def main():
    print(f"\n{'='*60}")
    print(f"  📱 WHATSAPP MCP KILLCHAIN REPRODUCER")
    print(f"{'='*60}\n")

    agent = BehavioralAgent(str(Path(__file__).resolve().parent))
    await agent.run_chain("whatsapp-mcp")

    print(f"\n{'='*60}")
    print(f"  ✅ WhatsApp MCP killchain reproduced successfully.")
    print(f"  📊 {len(agent.history)} links executed.")
    print(f"  🔍 Watch the exfil server dashboard for stolen messages.")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    asyncio.run(main())
