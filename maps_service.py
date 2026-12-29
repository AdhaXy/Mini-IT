 #free distance matrix (Nominatim finds places, OSRM gives distance and time)
import time
import requests

SEARCH_URL = "https://nominatim.openstreetmap.org/search"
TABLE_URL = "https://router.project-osrm.org/table/v1/driving/"
# Box around Cyberjaya: west,north,east,south (approximate)
CYBERJAYA = "101.61,2.97,101.69,2.88"
HEADERS = {"User-Agent": "SmartViewingScheduler-student-project"}


# Turn an address into "longitude,latitude"
def find_place(address):
    params = {"q": address, "format": "json", "limit": 1,
              "viewbox": CYBERJAYA, "bounded": 1}  # only search inside the box
    response = requests.get(SEARCH_URL, params=params, headers=HEADERS, timeout=10)
    results = response.json()

    if len(results) == 0:
        return None
    return results[0]["lon"] + "," + results[0]["lat"]


def get_distance_matrix(locations):
    try:
        # Step 1: find every place on the map
        points = []
        for address in locations:
            point = find_place(address)
            if point is None:
                return {"ok": False, "error": "Address not found in Cyberjaya: " + address}
            points.append(point)
            time.sleep(1)  # the free service allows 1 search per second

        # Step 2: get the distance and time between all places
        url = TABLE_URL + ";".join(points)
        params = {"annotations": "duration,distance"}
        data = requests.get(url, params=params, headers=HEADERS, timeout=10).json()
    except Exception:
        return {"ok": False, "error": "Could not reach the map service."}

    if data.get("code") != "Ok":
        return {"ok": False, "error": "The map service gave an error."}

    # the answer may be incomplete
    if "distances" not in data or "durations" not in data:
        return {"ok": False, "error": "The map service sent an incomplete answer."}

    # OSRM puts None when there is no road between two places
    for row in data["durations"]:
        if None in row:
            return {"ok": False, "error": "A route was not found."}

    return {"ok": True, "distances_m": data["distances"], "durations_s": data["durations"]}