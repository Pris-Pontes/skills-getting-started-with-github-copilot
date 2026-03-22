from fastapi.testclient import TestClient

from src.app import app

client = TestClient(app)


def test_root_redirects_to_static_index():
    response = client.get("/")
    assert response.status_code == 200
    assert "index.html" in response.url.path


def test_get_activities():
    response = client.get("/activities")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert "Chess Club" in data
    assert isinstance(data["Chess Club"], dict)


def test_signup_for_activity_success():
    email = "tester@mergington.edu"
    activity = "Chess Club"

    post_resp = client.post(f"/activities/{activity}/signup", params={"email": email})
    assert post_resp.status_code == 200
    assert post_resp.json() == {"message": f"Signed up {email} for {activity}"}

    get_resp = client.get("/activities")
    assert email in get_resp.json()[activity]["participants"]


def test_signup_for_activity_not_found():
    resp = client.post("/activities/Nonexistent/signup", params={"email": "x@x.com"})
    assert resp.status_code == 404
    assert resp.json()["detail"] == "Activity not found"


def test_signup_duplicate_participant():
    activity = "Chess Club"
    email = "michael@mergington.edu"  # existing participant
    resp = client.post(f"/activities/{activity}/signup", params={"email": email})
    assert resp.status_code == 400
    assert resp.json()["detail"] == "Student already signed up for this activity"


def test_remove_participant_success():
    activity = "Chess Club"
    email = "michael@mergington.edu"

    delete_resp = client.delete(f"/activities/{activity}/participants", params={"email": email})
    assert delete_resp.status_code == 200
    assert delete_resp.json() == {"message": f"Removed {email} from {activity}"}

    get_resp = client.get("/activities")
    assert email not in get_resp.json()[activity]["participants"]


def test_remove_participant_not_found():
    activity = "Chess Club"
    email = "notregistered@mergington.edu"

    delete_resp = client.delete(f"/activities/{activity}/participants", params={"email": email})
    assert delete_resp.status_code == 404
    assert delete_resp.json()["detail"] == "Participant not found"


def test_remove_activity_not_found():
    delete_resp = client.delete("/activities/Nonexistent/participants", params={"email": "x@x.com"})
    assert delete_resp.status_code == 404
    assert delete_resp.json()["detail"] == "Activity not found"
