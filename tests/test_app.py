from fastapi.testclient import TestClient

from src.app import activities, app


client = TestClient(app)


def test_unregister_removes_participant():
    activity_name = "Soccer Team"
    email = "test-student@mergington.edu"
    participants = activities[activity_name]["participants"]
    original_participants = participants.copy()
    participants.extend([email, email])

    try:
        response = client.delete(
            f"/activities/{activity_name}/signup",
            params={"email": email},
        )

        assert response.status_code == 200
        assert email not in participants
    finally:
        participants[:] = original_participants


def test_unregister_returns_not_found_for_missing_participant():
    response = client.delete(
        "/activities/Soccer Team/signup",
        params={"email": "not-registered@mergington.edu"},
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Student is not signed up for this activity"
