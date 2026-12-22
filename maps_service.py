# Google Maps Distance Matrix API
# This file asks Google for the driving distance and time between places.

import os
import requests

URL = "https://maps.googleapis.com/maps/api/distancematrix/json"


# locations is a list like ["KLCC, Kuala Lumpur", "Putrajaya", "Cyberjaya"]
def get_distance_matrix(locations):
    # get the API key (we keep it outside the code so it stays secret)
    key = os.environ.get("GOOGLE_MAPS_API_KEY")
    if key is None or key == "":
        return {"ok": False, "error": "API key is missing."}

    # we need at least 2 places
    if len(locations) < 2:
        return {"ok": False, "error": "Please give at least 2 locations."}

    # join all the places into one text, separated by "|"
    places = "|".join(locations)

    # the information we send to Google
    params = {
        "origins": places,
        "destinations": places,
        "mode": "driving",
        "key": key,
    }

    # send the request to Google
    try:
        response = requests.get(URL, params=params, timeout=10)
        data = response.json()
    except Exception:
        return {"ok": False, "error": "Could not get an answer from Google."}

    # check that Google says OK
    if data.get("status") != "OK":
        return {"ok": False, "error": "Google error: " + str(data.get("status"))}

    # make 2 tables: distance (in metres) and time (in seconds)
    distances = []
    durations = []

    for row in data["rows"]:
        distance_row = []
        duration_row = []
        for element in row["elements"]:
            if element["status"] != "OK":
                return {"ok": False, "error": "A route was not found."}
            distance_row.append(element["distance"]["value"])
            duration_row.append(element["duration"]["value"])
        distances.append(distance_row)
        durations.append(duration_row)

    return {"ok": True, "distances_m": distances, "durations_s": durations}