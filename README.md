# Smart Viewing Scheduler

A Flask web app that plans an optimal property viewing day. The user enters a starting location, a tour date and start time, and the properties to visit with a viewing duration for each. The app validates the form and (in progress) orders the stops and builds a timed itinerary with a lunch break.

## Features so far
- Tour setup form (starting location, date, start time)
- Add and remove property cards (up to 8) with viewing duration
- Form validation with clear error messages
- Responsive layout for desktop, tablet and phone

## Requirements
- Python 3.10 or newer
- Flask (see `requirements.txt`)

## How to run
1. Clone the repository and open the project folder.
2. (Optional) Create a virtual environment: `python -m venv venv`, then activate it.
3. Install the dependencies: `pip install -r requirements.txt`
4. Start the app: `python app.py`
5. Open http://127.0.0.1:5000 in your browser.

## Project structure
- `app.py`: Flask routes and form validation
- `templates/index.html`: the web page
- `static/style.css`: styling
- `static/script.js`: add/remove property cards and the Clear Form button

## Team
CSP1123 Mini Project group members 
1) Laila 
- Designed and structured the responsive web layout, styling cards, form inputs, and timeline UI components 
- Implemented request data parsing, input validation, and route endpoint handling 
2) Syazwan 
- Implemented the core Flask server, Google Maps Distance Matrix API integration, and route optimization logic.
- Coded the asynchronous API fetch calls, payload serialization, and server error handling.
3) Adha
- Developed dynamic property input handlers (add/remove property rows) and the itinerary timeline DOM rendering engine.
- Implemented schedule timestamp math, arrival/departure calculations, and automated lunch-break injection logic.