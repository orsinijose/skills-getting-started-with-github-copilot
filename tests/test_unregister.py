def test_unregister_removes_only_the_selected_registration(client):
    response = client.delete(
        "/activities/Chess%20Club/signup", params={"email": "student+1@example.com"}
    )

    assert response.status_code == 200
    data = client.get("/activities").json()
    assert data["Chess Club"]["participants"] == ["other@example.com"]
    assert data["Art Club"]["participants"] == ["student+1@example.com"]


def test_unregister_missing_registration_or_activity(client, activity_data):
    response = client.delete(
        "/activities/Chess%20Club/signup", params={"email": "missing@example.com"}
    )
    assert response.status_code == 404
    assert response.json()["detail"] == "Student is not signed up for this activity"
    assert activity_data["Chess Club"]["participants"] == [
        "student+1@example.com",
        "other@example.com",
    ]

    response = client.delete(
        "/activities/Unknown/signup", params={"email": "student+1@example.com"}
    )
    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"
