import unittest
from backend.user_auth import signup, login

class TestAuth(unittest.TestCase):
    def test_signup_login(self):
        self.assertTrue(signup("user", "pass"))
        self.assertFalse(signup("user", "pass2"))  # already exists
        self.assertTrue(login("user", "pass"))
        self.assertFalse(login("user", "wrongpass"))

if __name__ == "__main__":
    unittest.main()