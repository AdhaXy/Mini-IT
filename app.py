from flask import Flask, render_template, request, redirect, url_for, jsonify
from maps_service import get_distance_matrix

app = Flask(__name__)

# the list where we save all the bookings
viewings = []
next_id = 1


# home page
@app.route("/")
def home():
    error = request.args.get("error")
    return render_template("index.html", viewings=viewings, error=error)


# add a booking
@app.route("/add", methods=["POST"])
def add():
    global next_id

    name = request.form.get("name")
    property_name = request.form.get("property")
    date = request.form.get("date")
    time = request.form.get("time")

    # check if any box is empty
    if name == "" or property_name == "" or date == "" or time == "":
        return redirect(url_for("home", error="Please fill in all the boxes."))

    # check if the time is already taken
    for v in viewings:
        if v["property"] == property_name and v["date"] == date and v["time"] == time:
            return redirect(url_for("home", error="That time is already booked."))

    # save the booking
    viewing = {
        "id": next_id,
        "name": name,
        "property": property_name,
        "date": date,
        "time": time,
    }
    viewings.append(viewing)
    next_id = next_id + 1

    return redirect(url_for("home"))


# delete a booking
@app.route("/delete/<int:viewing_id>", methods=["POST"])
def delete(viewing_id):
    for v in viewings:
        if v["id"] == viewing_id:
            viewings.remove(v)
    return redirect(url_for("home"))


# show all bookings as JSON
@app.route("/api/viewings")
def api_viewings():
    return jsonify(viewings)


# placeholder for route (the route optimisation is not done yet)
@app.route("/api/optimise", methods=["POST"])
def optimise():
    data = request.get_json()
    if data is None or "locations" not in data:
        return jsonify({"error": "Please send locations."}), 400
    return jsonify({"message": "Not done yet (Part 3)", "order": data["locations"]})

# Part 2: get distance and time between locations
@app.route("/api/distance", methods=["POST"])
def api_distance():
    data = request.get_json()
    if data is None or "locations" not in data:
        return jsonify({"error": "Please send locations."}), 400

    result = get_distance_matrix(data["locations"])
    if result["ok"] == False:
        return jsonify({"error": result["error"]}), 502
    return jsonify(result)

# page not found
@app.errorhandler(404)
def not_found(e):
    return "<h1>404 - Page not found</h1>", 404


if __name__ == "__main__":
    app.run(debug=True)
