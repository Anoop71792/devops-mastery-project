from flask import Flask, jsonify

app = Flask(__name__)

WELCOME = "Welcome to the DevOps Journey app by Anoop H! [MAIN]"


@app.route("/")
def home():
    return WELCOME


@app.route("/health")
def health():
    return jsonify({"status": "UP"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
