import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from src.app import activities, app


class UnregisterTests(unittest.TestCase):
    def setUp(self):
        self.activities = patch.dict(
            activities,
            {
                "Chess Club": {"participants": ["student+1@example.com", "other@example.com"]},
                "Art Club": {"participants": ["student+1@example.com"]},
            },
            clear=True,
        )
        self.activities.start()
        self.addCleanup(self.activities.stop)
        self.client = TestClient(app)

    def test_unregister_removes_only_the_selected_registration(self):
        response = self.client.delete(
            "/activities/Chess%20Club/signup", params={"email": "student+1@example.com"}
        )

        self.assertEqual(response.status_code, 200)
        data = self.client.get("/activities").json()
        self.assertEqual(data["Chess Club"]["participants"], ["other@example.com"])
        self.assertEqual(data["Art Club"]["participants"], ["student+1@example.com"])

    def test_unregister_missing_registration_or_activity(self):
        response = self.client.delete(
            "/activities/Chess%20Club/signup", params={"email": "missing@example.com"}
        )
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json()["detail"], "Student is not signed up for this activity")
        self.assertEqual(activities["Chess Club"]["participants"], ["student+1@example.com", "other@example.com"])

        response = self.client.delete(
            "/activities/Unknown/signup", params={"email": "student+1@example.com"}
        )
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json()["detail"], "Activity not found")
