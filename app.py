from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

viewings = []
next_id = 1


# check if the same property already has a viewing at that date and time
def is_double_booked(property_name, date, time):
    for v in viewings:
        if v["property"] == property_name and v["date"] == date and v["time"] == time:
            return True
    return False


# HOME PAGE 
@app.route("/")
def home():
    error = request.args.get("error")  # message if something went wrong
    return render_template("index.html", viewings=viewings, error=error)


# ADD A VIEWING 
@app.route("/add", methods=["POST"])
def add_viewing():
    global next_id

    # get the data from the form
    name = request.form.get("name", "").strip()
    property_name = request.form.get("property", "").strip()
    date = request.form.get("date", "")
    time = request.form.get("time", "")

    # make sure nothing is empty
    if name == "" or property_name == "" or date == "" or time == "":
        return redirect(url_for("home", error="Please fill in all the fields."))

    # make sure the slot is free
    if is_double_booked(property_name, date, time):
        return redirect(url_for("home", error="That time is already booked for this property."))

    new_viewing = {
        "id": next_id,
        "name": name,
        "property": property_name,
        "date": date,
        "time": time,
    }
    viewings.append(new_viewing)
    next_id += 1

    return redirect(url_for("home"))


# DELETE A VIEWING
@app.route("/delete/<int:viewing_id>", methods=["POST"])
def delete_viewing(viewing_id):
    for v in viewings:
        if v["id"] == viewing_id:
            viewings.remove(v)
            break
    return redirect(url_for("home"))


# API - returns all the viewings as JSON (useful for testing)
@app.route("/api/viewings")
def api_viewings():
    return jsonify(viewings)


# page not found
@app.errorhandler(404)
def page_not_found(e):
    return "<h1>404 - Page not found</h1><a href='/'>Go back home</a>", 404


# start the server
if __name__ == "__main__":
    app.run(debug=True)
