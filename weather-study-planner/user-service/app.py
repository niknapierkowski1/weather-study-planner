from flask import Flask, jsonify

app = Flask(__name__)

users = {
    "1": {
        "userId": "1",
        "focusMinutes": 50,
        "breakMinutes": 10,
        "prefersIndoor": True
    }
}

@app.route("/users/<user_id>")
def get_user(user_id):
    user = users.get(user_id)

    if user is None:
        return jsonify({"error": "User not found"}), 404

    return jsonify(user)

if __name__ == "__main__":
    app.run(port=5002)
