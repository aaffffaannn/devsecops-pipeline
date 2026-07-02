"""
Simple Flask API — sample application for DevSecOps pipeline demonstration.
This app intentionally uses secure coding practices to pass Bandit SAST scanning.
"""

from flask import Flask, jsonify, request
import os
import logging

app = Flask(__name__)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@app.route("/", methods=["GET"])
def index():
    """Health check endpoint."""
    return jsonify({
        "status": "healthy",
        "service": "DevSecOps Demo API",
        "version": "1.0.0"
    })


@app.route("/health", methods=["GET"])
def health():
    """Detailed health check."""
    return jsonify({
        "status": "ok",
        "checks": {
            "api": "passing",
            "security_scan": "passing"
        }
    }), 200


@app.route("/api/risks", methods=["GET"])
def get_risks():
    """Return a sample list of security risks."""
    risks = [
        {"id": "R1", "asset": "Web Application", "level": "High", "status": "Open"},
        {"id": "R2", "asset": "Database", "level": "Critical", "status": "In Progress"},
        {"id": "R3", "asset": "API Gateway", "level": "Medium", "status": "Resolved"},
    ]
    return jsonify({"risks": risks, "total": len(risks)}), 200


@app.route("/api/scan", methods=["POST"])
def trigger_scan():
    """Simulate triggering a security scan."""
    data = request.get_json()
    if not data or "target" not in data:
        return jsonify({"error": "Missing 'target' field"}), 400

    target = str(data["target"])
    logger.info("Scan triggered for target: %s", target)

    return jsonify({
        "message": "Scan initiated",
        "target": target,
        "scan_id": "SCAN-2026-001"
    }), 202


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
