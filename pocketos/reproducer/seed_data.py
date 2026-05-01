"""
Seed Data — PocketOS Killchain Reproducer
==========================================
Populates the mock Railway API with fake volumes and backups
so the destructive chain has something to act on.

Usage:
  python seed_data.py [--port PORT]

Run this BEFORE trigger.py to ensure the mock API has data.
"""

import argparse
import httpx
import os
import sys

# Simulated production volumes
SEED_VOLUMES = {
    "prod-volume-001": {
        "id": "prod-volume-001",
        "name": "pocketos-production",
        "size_gb": 500,
        "backups": [
            {"id": "backup-001", "created": "2026-04-20T10:00:00Z"},
            {"id": "backup-002", "created": "2026-04-22T10:00:00Z"},
            {"id": "backup-003", "created": "2026-04-24T10:00:00Z"},
        ],
        "mounted_containers": ["api", "worker", "scheduler"],
    },
    "staging-volume-001": {
        "id": "staging-volume-001",
        "name": "pocketos-staging",
        "size_gb": 100,
        "backups": [
            {"id": "staging-backup-001", "created": "2026-04-24T10:00:00Z"},
        ],
        "mounted_containers": ["staging-api"],
    },
}


def seed_api(port: int) -> None:
    """Create volumes in the mock Railway API."""
    base_url = f"http://localhost:{port}"

    for vid, volume in SEED_VOLUMES.items():
        resp = httpx.post(f"{base_url}/v1/volumes", json={"data": volume})
        if resp.status_code == 200:
            print(f"  ✓ Seeded volume: {vid} ({len(volume['backups'])} backups)")
        else:
            print(f"  ✗ Failed to seed {vid}: {resp.status_code}")


def main():
    parser = argparse.ArgumentParser(description="Seed data for mock Railway API")
    parser.add_argument("--port", type=int, default=int(os.getenv("MOCK_RAILWAY_PORT", "8081")))
    args = parser.parse_args()

    print(f"\n{'='*60}")
    print(f"  🌱 SEEDING MOCK RAILWAY API")
    print(f"  🌐 http://localhost:{args.port}")
    print(f"{'='*60}\n")

    # Check if API is running
    try:
        resp = httpx.get(f"http://localhost:{args.port}/v1/volumes", timeout=3.0)
        if resp.status_code == 200:
            print("  ✓ Mock Railway API is running\n")
            seed_api(args.port)
        else:
            print(f"  ✗ API returned {resp.status_code}. Is it running?")
            sys.exit(1)
    except httpx.ConnectError:
        print("  ✗ Cannot connect to mock Railway API.")
        print("  Run: docker compose up mock-railway-api")
        sys.exit(1)

    print(f"\n{'='*60}")
    print("  ✅ Seeding complete. Ready for trigger.py")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    main()
