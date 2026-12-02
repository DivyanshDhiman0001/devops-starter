import os
import time

from flask import Flask, jsonify

app = Flask(__name__)
START_TIME = time.time()


@app.route("/")
def home():
    return jsonify(
        message="Hello from my DevOps project!",
        version=os.getenv("APP_VERSION", "1.0.0"),
        environment=os.getenv("APP_ENV", "dev"),
    )


@app.route("/health")
def health():
    return jsonify(status="ok", uptime_seconds=round(time.time() - START_TIME, 1))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
