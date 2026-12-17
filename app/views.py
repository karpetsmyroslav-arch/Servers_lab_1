from datetime import datetime, timezone

from flask import Flask, jsonify

app = Flask(__name__)


def utc_timestamp():
    """Поточний час UTC у форматі ISO 8601."""
    return datetime.now(timezone.utc).isoformat()


@app.get("/healthz/live")
def liveness_check():
    """Перевірка життєздатності процесу застосунку (Liveness)."""
    return jsonify({"status": "alive", "timestamp": utc_timestamp()}), 200


@app.get("/healthz/ready")
def readiness_check():
    """Перевірка готовності застосунку до обробки трафіку (Readiness)."""
    # На етапі лабораторної №1 підключення до БД відсутнє
    return jsonify(
        {
            "status": "ready",
            "database": "not_connected_yet",
            "timestamp": utc_timestamp(),
        }
    ), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
