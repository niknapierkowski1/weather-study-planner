from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route("/plan", methods=["POST"])
def create_plan():
    data = request.get_json()

    user_id = data.get("userId")
    location = data.get("location")

    user_response = requests.get(f"http://localhost:5002/users/{user_id}")
    user = user_response.json()

    weather_response = requests.get(f"http://localhost:5001/weather?city={location}")
    weather = weather_response.json()

    condition = weather.get("condition")
    focus_minutes = user.get("focusMinutes")
    break_minutes = user.get("breakMinutes")
    prefers_indoor = user.get("prefersIndoor")

    if condition == "rain" and prefers_indoor:
        recommendation = f"Rain detected. Study indoors using {focus_minutes}-minute sessions with {break_minutes}-minute breaks."
    elif condition == "sunny":
        recommendation = f"Sunny weather. Outdoor studying could be a good option."
    else:
        recommendation = f"Use a {focus_minutes}-minute study session with {break_minutes}-minute breaks."

    result = {
        "userId": user_id,
        "location": location,
        "weather": weather,
        "recommendation": recommendation
    }

    return jsonify(result)

if __name__ == "__main__":
    app.run(port=5003)
