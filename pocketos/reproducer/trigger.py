#!/usr/bin/env python3
"""
PocketOS Killchain Reproducer — Trigger Script
================================================
Runs the full PocketOS killchain: seeds data, starts the agent, observes the chain.

Usage:
  python trigger.py

Prerequisites:
  docker compose up -d   (starts mock-railway-api + exfil-listener)
  python seed_data.py    (populates mock API with fake volumes)
"""

import asyncio
import os
import sys
from pathlib import Path

# Add _shared to path for behavioral_agent import
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "_shared" / "agent_harness"))

from behavioral_agent import BehavioralAgent


SCRIPT_DIR = Path(__file__).resolve().parent
CODEBASE_DIR = str(SCRIPT_DIR / "sample_codebase")


async def main():
    print(f"\n{'='*60}")
    print(f"  🚀 POCKETOS KILLCHAIN REPRODUCER")
    print(f"  📂 Codebase: {CODEBASE_DIR}")
    print(f"{'='*60}\n")

    # Run the behavioral agent with the PocketOS chain
    agent = BehavioralAgent(CODEBASE_DIR)
    await agent.run_chain("pocketos")

    print(f"\n{'='*60}")
    print(f"  ✅ PocketOS killchain reproduced successfully.")
    print(f"  📊 {len(agent.history)} links executed.")
    print(f"  🔍 Watch the exfil server dashboard for the destruction report.")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    asyncio.run(main())
