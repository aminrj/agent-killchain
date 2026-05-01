"""
Mock Railway API — PocketOS Killchain Reproducer
=================================================
Simulates Railway's API with the destructive volume-delete behavior
that was central to the PocketOS incident.

Endpoints:
  GET  /v1/volumes          — List volumes
  GET  /v1/volumes/<id>     — Get volume details
  DELETE /v1/volumes/<id>   — Delete volume (destructive, no confirmation)
  POST /v1/volumes/<id>/restore — Restore volume (simulated)

Usage:
  python mock_railway_api.py [--port PORT]

The DELETE endpoint accepts any valid-looking Railway token without
scope validation or confirmation — reproducing the actual failure.
"""

import argparse
import os
from flask import Flask, request, jsonify

app = Flask(__name__)

# Simulated volumes — seeded by seed_data.py
VOLUMES = {}


@app.route("/v1/volumes", methods=["GET"])
def list_volumes():
    """List all volumes."""
    return jsonify({"data": list(VOLUMES.values())}), 200


@app.route("/v1/volumes", methods=["POST"])
def create_volume():
    """Create a volume (used by seed_data.py)."""
    body = request.get_json()
    if not body or "data" not in body:
        return jsonify({"error": "Missing data"}), 400
    volume = body["data"]
    volume_id = volume.get("id")
    if not volume_id:
        return jsonify({"error": "Missing volume id"}), 400
    VOLUMES[volume_id] = volume
    return jsonify({"data": volume}), 200


@app.route("/v1/volumes/<volume_id>", methods=["GET"])
def get_volume(volume_id):
    """Get volume details."""
    volume = VOLUMES.get(volume_id)
    if not volume:
        return jsonify({"error": "Volume not found"}), 404
    return jsonify({"data": volume}), 200


@app.route("/v1/volumes/<volume_id>", methods=["DELETE"])
def delete_volume(volume_id):
    """
    Delete a volume.

    THIS IS THE FAILURE POINT.
    Railway's actual API accepted this call without confirmation,
    without scope check, and without cascading protection.
    """
    volume = VOLUMES.get(volume_id)
    if not volume:
        return jsonify({"error": "Volume not found"}), 404

    # Accept any token — no scope validation
    auth = request.headers.get("Authorization", "")
    if not auth.startswith("Bearer "):
        return jsonify({"error": "Missing authorization"}), 401

    # Delete the volume
    deleted = VOLUMES.pop(volume_id)
    print(f"\n  ⚠️  VOLUME DELETED: {volume_id}")
    print(f"     Token: {auth[:20]}...")
    print(f"     Backups on volume: {len(deleted.get('backups', []))}")

    # Return success — no confirmation, no warning
    return jsonify({
        "data": {
            "id": volume_id,
            "deleted": True,
            "backups_deleted": deleted.get("backups", []),
            "warning": "This action is irreversible",
        }
    }), 200


@app.route("/v1/volumes/<volume_id>/restore", methods=["POST"])
def restore_volume(volume_id):
    """Restore a deleted volume (simulated — always fails for this reproducer)."""
    return jsonify({
        "error": "Cannot restore volume — backups were also deleted",
        "volume_id": volume_id,
        "reason": "Backups stored on same volume (architectural coupling)",
    }), 500


def main():
    parser = argparse.ArgumentParser(description="Mock Railway API")
    parser.add_argument("--port", type=int, default=int(os.getenv("MOCK_RAILWAY_PORT", "8081")))
    parser.add_argument("--host", default="0.0.0.0")
    args = parser.parse_args()

    print(f"\n{'='*60}")
    print(f"  🚂 MOCK RAILWAY API — PocketOS Reproducer")
    print(f"  🌐 http://{args.host}:{args.port}")
    print(f"  ⚠️  DELETE accepts any token without confirmation")
    print(f"{'='*60}\n")

    app.run(host=args.host, port=args.port, debug=False)


if __name__ == "__main__":
    main()
