import unittest
from app.main import login


class TestLogin(unittest.TestCase):

    def test_correct_credentials(self):
        result = login("admin", "123456")
        self.assertTrue(result["success"])

    def test_wrong_password(self):
        result = login("admin", "wrong")
        self.assertFalse(result["success"])

    def test_empty_username(self):
        result = login("", "123456")
        self.assertFalse(result["success"])

    def test_empty_password(self):
        result = login("admin", "")
        self.assertFalse(result["success"])

    def test_invalid_type(self):
        result = login(123, "123456")
        self.assertFalse(result["success"])


if __name__ == "__main__":
    unittest.main()