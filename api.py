# Connects the form, maps, route order and schedule (Python only)
from flask import Blueprint, request, jsonify, render_template_string
 
from maps_service import get_distance_matrix
from optimiser import nearest_neighbour
from pages import parse_tour_form  # Laila's validation
from schedule import build_schedule

api = Blueprint("api", __name__)

#simple result page, until the timeline design is ready
RESULT_PAGE = """
<h1>Your route</h1>
{% for message in error %}<p style="color:red">{{message}}</p>{% endfor %}
{% if plan %}
<p>Start: {{ plan.start_location }}, {{ plan.date}} at {{ plan.start_time }}</p>
<h2>Timeline</h2>
<ul>
{% for line in timeline %}<li>{{line}}</li>{% endfor %}
</ul>
{% endif %}
<p><a href="/">Back</a></p>
"""


def make_timeline(plan):
    """Put the visits and lunch in time order, as lines of text."""
    lines = []
    lunch = plan["lunch"]
    lunch_added = False

    for stop in plan["stops"]:
        # lunch comes before the first visit that starts after it
        if lunch and not lunch_added and lunch["start"] < stop["arrival"]:
            lines.append(f"{lunch['start']} to {lunch['end']}: Lunch break")
            lunch_added = True


        km = round(stop["distance_m"] / 1000, 1)
        minutes = round(stop["travel_s"] / 60)
        lines.append(f"{stop['arrival']} to {stop['departure']}: {stop['title']}, "
                     f"{stop['address']} ({km} km, {minutes} min drive)")

    # lunch after the last visit
    if lunch and not lunch_added:    
        lines.append(f"{lunch['start']} to {lunch['end']}: LUNCH BREAK")
    return lines        
