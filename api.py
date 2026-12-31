# Connects the form, maps, route order and schedule (Python only)
from flask import Blueprint, request, jsonify, render_template_string
 
from maps_service import get_distance_matrix
from optimiser import nearest_neighbour
from pages import parse_tour_form  # Laila's validation
from schedule import build_schedule

