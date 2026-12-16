import base64
import unittest
from unittest.mock import patch

import app as app_module


class AdminAuthTests(unittest.TestCase):
    def setUp(self):
        self.client = app_module.app.test_client()

    def test_admin_route_fails_closed_when_credentials_are_unset(self):
        with patch.object(app_module, "ADMIN_USER", None), patch.object(app_module, "ADMIN_PASS", None):
            response = self.client.get("/admin")

        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.get_json(), {"error": "Admin authentication is not configured"})

    def test_admin_route_rejects_invalid_credentials(self):
        with patch.object(app_module, "ADMIN_USER", "admin-user"), patch.object(app_module, "ADMIN_PASS", "strong-secret"):
            response = self.client.get("/admin")

        self.assertEqual(response.status_code, 401)

    def test_admin_route_accepts_configured_credentials(self):
        with patch.object(app_module, "ADMIN_USER", "admin-user"), patch.object(app_module, "ADMIN_PASS", "strong-secret"):
            authorization = base64.b64encode(b"admin-user:strong-secret").decode("ascii")
            response = self.client.get("/admin", headers={"Authorization": f"Basic {authorization}"})

        self.assertEqual(response.status_code, 200)


if __name__ == "__main__":
    unittest.main()
