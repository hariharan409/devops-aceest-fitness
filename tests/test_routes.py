
import json
import pytest
from app import create_app

@pytest.fixture()
def client():
    app = create_app()
    app.config.update({"TESTING": True})
    with app.test_client() as client:
        yield client

def test_health_ok(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json["status"] == "ok"

def test_list_workouts_initially_empty(client):
    resp = client.get("/api/workouts")
    assert resp.status_code == 200
    assert resp.json["workouts"] == []
    assert resp.json["total"] == 0

def test_add_workout_and_list(client):
    payload = {"workout": "Running", "duration": 30}
    resp = client.post("/api/workouts", data=json.dumps(payload), content_type="application/json")
    assert resp.status_code == 201
    assert resp.json["entry"] == payload

    # Now list should show one
    resp2 = client.get("/api/workouts")
    assert resp2.status_code == 200
    assert resp2.json["total"] == 1
    assert resp2.json["workouts"][0] == payload

@pytest.mark.parametrize("bad_payload, expected_substring", [
    ({}, "'workout' is required"),
    ({"workout": 123, "duration": 30}, "must be a string"),
    ({"workout": "Run"}, "'duration' is required"),
    ({"workout": "Run", "duration": "x"}, "must be an integer"),
    ({"workout": "Run", "duration": 0}, "between 1 and 1440"),
])
def test_input_validation(client, bad_payload, expected_substring):
    resp = client.post("/api/workouts", data=json.dumps(bad_payload), content_type="application/json")
    assert resp.status_code == 400
    assert expected_substring in resp.json["error"]
