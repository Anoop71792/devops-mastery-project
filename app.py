import os
from flask import Flask, jsonify
import redis

app = Flask(__name__)

WELCOME = "Welcome to the DevOps Journey app by Anoop H!"

redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "localhost"),
    port=int(os.getenv("REDIS_PORT", 6379)),
    decode_responses=True
)


@app.route("/")
def home():
    return WELCOME


@app.route("/health")
def health():
    return jsonify({"status": "UP"})


@app.route("/about")
def about():
    return jsonify({
        "owner": "Anoop H",
        "project": "DevOps Journey"
    })


@app.route("/visits")
def visits():
    try:
        count = redis_client.incr("visit_count")
        return jsonify({"visits": count})
    except redis.RedisError:
        return jsonify({"error": "Redis unavailable"}), 503


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
