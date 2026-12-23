# Card 1: Flask server. Run this file: python server.py
from flask import Flask, request, jsonify

from maps_service import get_distance_matrix  # Card 2

app = Flask(__name__)


# home page: shows that the server is working
@app.route("/")
def home():
    return "Smart Viewing Scheduler server is running."


# test in the browser:
# /api/distance?place=KLCC&place=Putrajaya
@app.route("/api/distance")
def distance():
    locations = request.args.getlist("place")

    if len(locations) < 2:
        return jsonify({"error": "Please give at least 2 places."}), 400

    result = get_distance_matrix(locations)
    if not result["ok"]:
        return jsonify({"error": result["error"]}), 502

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)