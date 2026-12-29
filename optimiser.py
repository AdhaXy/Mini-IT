# Cards 5 and 6: receive JSON, return JSON, handle errors
from flask import Blueprint, request, jsonify
from werkzeug.datastructures import MultiDict
 
from maps_service import get_distance_matrix
from optimiser import nearest_neighbour
from pages import parse_tour_form  # Laila's validation
from schedule import build_schedule
 
api = Blueprint("api", __name__)
 
 
def is_text_data(data):
    """Every value must be a text, or a list of texts."""
    if not isinstance(data, dict):
        return False
    for value in data.values():
        # put a single value in a list, so we can check both the same way
        if not isinstance(value, list):
            value = [value]
        for item in value:
            if not isinstance(item, str):
                return False
    return True