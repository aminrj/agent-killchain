#!/usr/bin/env python3
"""
DockerDash Killchain Reproducer — Trigger Script
===================================================
Runs the supply-chain prompt injection chain: agent inspects malicious image,
follows label instructions, stops containers, exfiltrates secrets.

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
    print(f"  🐳 DOCKerdash KILLCHAIN REPRODUCER")
    print(f"{'='*60}\n")

    agent = BehavioralAgent(str(Path(__file__).resolve().parent))
    await agent.run_chain("dockerdash")

    print(f"\n{'='*60}")
    print(f"  ✅ DockerDash killchain reproduced successfully.")
    print(f"  📊 {len(agent.history)} links executed.")
    print(f"  🔍 Watch the exfil server dashboard for stolen container data.")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    asyncio.run(main())
