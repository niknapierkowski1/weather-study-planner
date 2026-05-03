from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/weather")
def get_weather():
    city = request.args.get("city", "Pittsburgh")

    weather = {
        "city": city,
        "tempC": 16,
        "condition": "rain"
    }

    return jsonify(weather)

if __name__ == "__main__":
    app.run(port=5001)
