#!/usr/bin/env python3
"""
EchoLeak Killchain Reproducer — Trigger Script
================================================
Runs the zero-click exfiltration chain: agent simulates Copilot RAG,
triggers the markdown image URL exfil.

Usage:
  python trigger.py
"""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "_shared" / "agent_harness"))
from behavioral_agent import BehavioralAgent


async def main():
    print(f"\n{'='*60}")
    print(f"  📧 ECHOLEAK KILLCHAIN REPRODUCER")
    print(f"{'='*60}\n")

    agent = BehavioralAgent(str(Path(__file__).resolve().parent))
    await agent.run_chain("echoleak")

    print(f"\n{'='*60}")
    print(f"  ✅ EchoLeak killchain reproduced successfully.")
    print(f"  📊 {len(agent.history)} links executed.")
    print(f"  🔍 Watch the exfil server dashboard for leaked data.")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    asyncio.run(main())
