"""
Local server for demand_forecasting_poc.html
Proxies /api/analyse → Anthropic Messages API

Usage:
  set ANTHROPIC_API_KEY=sk-ant-...
  python server.py
Then open http://localhost:5000 in your browser.
"""

import os, json, urllib.request, urllib.error
from flask import Flask, send_file, request, jsonify

app = Flask(__name__)

ANTHROPIC_URL = "https://api.anthropic.com/v1/messages"
ANTHROPIC_VERSION = "2023-06-01"


@app.route("/")
def index():
    return send_file("demand_forecasting_poc.html")


@app.route("/api/analyse", methods=["POST"])
def analyse():
    api_key = os.environ.get("ANTHROPIC_API_KEY", "")
    if not api_key:
        return jsonify({"error": {"message": "ANTHROPIC_API_KEY not set. Run: set ANTHROPIC_API_KEY=sk-ant-..."}}), 500

    payload = request.get_data()

    req = urllib.request.Request(
        ANTHROPIC_URL,
        data=payload,
        headers={
            "x-api-key": api_key,
            "anthropic-version": ANTHROPIC_VERSION,
            "content-type": "application/json",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            body = resp.read()
        return app.response_class(body, status=200, mimetype="application/json")
    except urllib.error.HTTPError as e:
        body = e.read()
        return app.response_class(body, status=e.code, mimetype="application/json")


if __name__ == "__main__":
    key_set = bool(os.environ.get("ANTHROPIC_API_KEY"))
    print("=" * 55)
    print("  Cleo AI — Demand Forecasting POC server")
    print("=" * 55)
    print(f"  API key loaded : {'YES' if key_set else 'NO — set ANTHROPIC_API_KEY first'}")
    print(f"  Open in browser: http://localhost:5000")
    print("=" * 55)
    app.run(host="127.0.0.1", port=5000, debug=False)
