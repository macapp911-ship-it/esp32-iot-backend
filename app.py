from flask import Flask, request, jsonify

app = Flask(__name__)

# Global device state
state = {
    "fan": "OFF"
}

@app.route("/state", methods=["GET", "POST"])
def fan_state():
    global state

    if request.method == "POST":
        data = request.get_json()
        if "fan" in data:
            state["fan"] = data["fan"]

    return jsonify(state)

@app.route("/")
def home():
    return "ESP32 IoT Backend is running"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
