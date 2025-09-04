
from flask import Blueprint, request, jsonify

bp = Blueprint("api", __name__)

# In-memory store to keep the app stateless & testable
_WORKOUTS = []

def _validate_payload(payload: dict):
    if not isinstance(payload, dict):
        return "Invalid JSON payload"
    workout = payload.get("workout")
    duration = payload.get("duration")
    if not workout or not isinstance(workout, str):
        return "'workout' is required and must be a string"
    if duration is None:
        return "'duration' is required"
    try:
        duration = int(duration)
    except (TypeError, ValueError):
        return "'duration' must be an integer"
    if duration <= 0 or duration > 1440:
        return "'duration' must be between 1 and 1440 minutes"
    return None

@bp.get("/workouts")
def list_workouts():
    return jsonify(workouts=_WORKOUTS, total=len(_WORKOUTS)), 200

@bp.post("/workouts")
def add_workout():
    payload = request.get_json(silent=True) or {}
    error = _validate_payload(payload)
    if error:
        return jsonify(error=error), 400
    entry = {"workout": payload["workout"], "duration": int(payload["duration"])}
    _WORKOUTS.append(entry)
    return jsonify(message="Workout added", entry=entry), 201
