 #free distance matrix (Nominatim finds places, OSRM gives distance and time)
import asyncio
import requests

SEARCH_URL = "https://nominatim.openstreetmap.org/search"
TABLE_URL = "https://router.project-osrm.org/table/v1/driving/"
HEADERS = {"User-Agent": "SmartViewingScheduler-student-project"}
# Box around Cyberjaya: west,north,east,south (approximate)
CYBERJAYA = "101.61,2.97,101.69,2.88"
HEADERS = {"User-Agent": "SmartViewingScheduler-student-project"}


#Send one request without blocking. timeout=10 handles slow replies.
async def fetch_json(url, params):
    response = await asyncio.to_thread(
        requests.get, url, params=params, headers=HEADERS, timeout=10
    )
    return response.json()

#Turn an address into "longitude,latitude" 
async def find_place(address):
    params = {"q": address, "format": "json", "limit": 1, "viewbox": CYBERJAYA, "bounded": 1}
    results = await fetch_json(SEARCH_URL, params)
    if len(results) == 0:
        return None
    return results[0]['lon'] + ","+ results[0]['lat']

async def fetch_matrix(locations):
    try:
        # Step 1: find each place, one at a time (limit: 1 search per second)
        points = []
        for address in locations:
            point = await find_place(address)
            if point is None:
               return {"ok": False, "error": "Address not found in Cyberjaya: " + address}
            points.append(point)
            await asyncio.sleep(1)


              # Step 2: get the distance and time between all places
        url = TABLE_URL + ";".join(points)
        data = await fetch_json(url, {"annotations": "duration,distance"})
    except Exception:
        return {"ok": False, "error": "Could not reach the map service."}
 
    # Step 3: check and process the answer
    if data.get("code") != "Ok":
        return {"ok": False, "error": "The map service gave an error."}
    if "distances" not in data or "durations" not in data:
        return {"ok": False, "error": "The map service sent an incomplete answer."}
    for row in data["durations"]:
        if None in row:
            return {"ok": False, "error": "A route was not found."}
 
    return {"ok": True, "distances_m": data["distances"], "durations_s": data["durations"]}

# api.py calls this normal function, which runs the async one
def get_distance_matrix(locations):
    return asyncio.run(fetch_matrix(locations))