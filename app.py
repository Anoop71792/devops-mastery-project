from flask import Flask, jsonify

app = Flask(__name__)

WELCOME = "Welcome to the DevOps Journey app by Anoop H! [DEVELOP]"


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
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
