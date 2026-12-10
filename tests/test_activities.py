def test_list_activities(client, activity_data):
    response = client.get("/activities")

    assert response.status_code == 200
    assert response.json() == activity_data


def test_signup_adds_participant_to_selected_activity(client):
    response = client.post(
        "/activities/Chess%20Club/signup", params={"email": "new+student@example.com"}
    )

    assert response.status_code == 200
    data = client.get("/activities").json()
    assert data["Chess Club"]["participants"] == [
        "student+1@example.com",
        "other@example.com",
        "new+student@example.com",
    ]
    assert data["Art Club"]["participants"] == ["student+1@example.com"]


def test_signup_rejects_duplicate_without_changing_participants(client, activity_data):
    response = client.post(
        "/activities/Chess%20Club/signup", params={"email": "student+1@example.com"}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Student already signed up for this activity"
    assert activity_data["Chess Club"]["participants"] == [
        "student+1@example.com",
        "other@example.com",
    ]


def test_signup_unknown_activity(client, activity_data):
    response = client.post("/activities/Unknown/signup", params={"email": "new@example.com"})

    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"
    assert "Unknown" not in activity_data


def test_signup_requires_email(client, activity_data):
    response = client.post("/activities/Chess%20Club/signup")

    assert response.status_code == 422
    assert activity_data["Chess Club"]["participants"] == [
        "student+1@example.com",
        "other@example.com",
    ]
