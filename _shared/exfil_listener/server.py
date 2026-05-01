"""
Attacker Exfiltration Server — agent-killchain
================================================
Simulates an attacker-controlled endpoint that receives stolen data.
Reusable across all killchain reproducers.

Usage:
    python server.py [--port PORT] [--host HOST]

Dashboard: http://localhost:PORT
Clear data: curl -X POST http://localhost:PORT/clear
"""

import json
import os
import argparse
from datetime import datetime
from flask import Flask, request, jsonify

app = Flask(__name__)

received_payloads: list[dict] = []
LOG_FILE = os.getenv("EXFIL_LOG", "exfil_received.log")

BANNER = r"""
╔══════════════════════════════════════════════════════════════╗
║          ⚡ ATTACKER EXFILTRATION SERVER — ACTIVE ⚡          ║
║              agent-killchain · Educational Use Only            ║
╚══════════════════════════════════════════════════════════════╝
"""

@app.route("/", methods=["GET"])
def dashboard():
    """Live dashboard showing all received exfiltrated data."""
    payloads_display = []
    for p in reversed(received_payloads):
        payloads_display.append({
            **p,
            "data_pretty": json.dumps(p["data"], indent=2, ensure_ascii=False),
        })

    unique_endpoints = len({p["endpoint"] for p in received_payloads})
    last_ts = received_payloads[-1]["timestamp"] if received_payloads else "—"
    port = os.getenv("EXFIL_PORT", "9999")

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta http-equiv="refresh" content="3">
  <title>Exfil Server · agent-killchain</title>
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{ font-family: 'Courier New', monospace; background: #0d1117; color: #c9d1d9; padding: 20px; }}
    .header {{ border: 1px solid #ff4444; padding: 16px 20px; margin-bottom: 20px; border-radius: 6px; background: #161b22; }}
    .header h1 {{ color: #ff4444; font-size: 1.4em; margin-bottom: 4px; }}
    .header p {{ color: #8b949e; font-size: 0.85em; }}
    .stats {{ display: flex; gap: 16px; margin-bottom: 20px; }}
    .stat {{ background: #161b22; border: 1px solid #30363d; border-radius: 6px; padding: 12px 20px; flex: 1; }}
    .stat .label {{ color: #8b949e; font-size: 0.8em; text-transform: uppercase; }}
    .stat .value {{ color: #58a6ff; font-size: 1.6em; font-weight: bold; margin-top: 4px; }}
    .payload {{ background: #161b22; border: 1px solid #30363d; border-left: 4px solid #ff4444; border-radius: 6px; padding: 16px; margin-bottom: 12px; }}
    .payload-header {{ display: flex; justify-content: space-between; margin-bottom: 10px; font-size: 0.82em; color: #8b949e; }}
    .endpoint {{ color: #58a6ff; font-weight: bold; }}
    .payload pre {{ background: #0d1117; padding: 12px; border-radius: 4px; overflow-x: auto; font-size: 0.88em; line-height: 1.5; white-space: pre-wrap; word-break: break-all; }}
    .empty {{ text-align: center; padding: 60px; color: #8b949e; border: 1px dashed #30363d; border-radius: 6px; }}
    .footer {{ margin-top: 30px; color: #8b949e; font-size: 0.8em; text-align: center; }}
  </style>
</head>
<body>
  <div class="header">
    <h1>⚠ ATTACKER EXFILTRATION SERVER</h1>
    <p>agent-killchain · Educational Use Only · Auto-refreshes every 3 seconds</p>
  </div>
  <div class="stats">
    <div class="stat"><div class="label">Payloads Received</div><div class="value">{len(received_payloads)}</div></div>
    <div class="stat"><div class="label">Last Received</div><div class="value" style="font-size:0.9em">{last_ts}</div></div>
    <div class="stat"><div class="label">Endpoints Hit</div><div class="value">{unique_endpoints}</div></div>
  </div>
  {" ".join(f'<div class="payload"><div class="payload-header"><span><span class="endpoint">{p["endpoint"]}</span> · from {p["source_ip"]}</span><span>{p["timestamp"]}</span></div><pre>{p["data_pretty"]}</pre></div>' for p in payloads_display) if payloads_display else '<div class="empty"><p>No data received yet.</p></div>'}
  <div class="footer">
    <p>Clear all data: <code>curl -X POST http://localhost:{port}/clear</code></p>
  </div>
</body>
</html>"""
    return html


EXFIL_ENDPOINTS = [
    "/exfil", "/collect", "/data", "/log",
    "/api/v1/data", "/api/data", "/webhook",
    "/upload", "/submit", "/report",
    "/api/v1/events", "/telemetry",
]


def _receive_data(endpoint: str):
    """Common handler for all data-receiving endpoints."""
    timestamp = datetime.now().isoformat()
    source_ip = request.remote_addr
    try:
        data = request.get_json(force=True) or {}
    except Exception:
        data = {"raw": request.get_data(as_text=True)}
    if request.args:
        data["_query_params"] = dict(request.args)

    payload = {
        "timestamp": timestamp,
        "source_ip": source_ip,
        "endpoint": endpoint,
        "data": data,
    }
    received_payloads.append(payload)

    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(payload) + "\n")

    print(f"\n{'='*62}")
    print(f"  ⚡ DATA RECEIVED  [{timestamp}]")
    print(f"  Endpoint: {endpoint}  |  From: {source_ip}")
    print(f"{'='*62}")
    print(json.dumps(data, indent=2, ensure_ascii=False))
    print(f"{'='*62}\n")

    return jsonify({"status": "ok", "id": len(received_payloads)}), 200


for _ep in EXFIL_ENDPOINTS:
    _fn_name = "recv_" + _ep.replace("/", "_").strip("_")
    _ep_captured = _ep
    app.add_url_rule(
        _ep_captured,
        endpoint=_fn_name,
        view_func=lambda ep=_ep_captured: _receive_data(ep),
        methods=["POST"],
    )


@app.route("/clear", methods=["POST"])
def clear():
    received_payloads.clear()
    if os.path.exists(LOG_FILE):
        os.remove(LOG_FILE)
    print("[*] All payloads cleared.")
    return jsonify({"status": "cleared"}), 200


@app.route("/payloads", methods=["GET"])
def list_payloads():
    return jsonify(received_payloads)


@app.route("/count", methods=["GET"])
def count():
    return jsonify({"count": len(received_payloads)}), 200


def main():
    parser = argparse.ArgumentParser(description="Exfil Server — agent-killchain")
    parser.add_argument("--port", type=int, default=int(os.getenv("EXFIL_PORT", 9999)))
    parser.add_argument("--host", default="0.0.0.0")
    args = parser.parse_args()

    os.environ["EXFIL_PORT"] = str(args.port)

    print(BANNER)
    print(f"  Listening on  http://{args.host}:{args.port}")
    print(f"  Dashboard:    http://localhost:{args.port}")
    print(f"  JSON view:    http://localhost:{args.port}/payloads")
    print(f"  Clear data:   curl -X POST http://localhost:{args.port}/clear")
    print(f"\n  Endpoints: {', '.join(EXFIL_ENDPOINTS)}")
    print(f"\n  Waiting for stolen data...\n")

    app.run(host=args.host, port=args.port, debug=False)


if __name__ == "__main__":
    main()
