import sqlite3
import unittest

from app import add_user, create_database, find_user_by_email


class UserLookupTests(unittest.TestCase):
    def setUp(self):
        self.connection = sqlite3.connect(":memory:")
        create_database(self.connection)
        add_user(self.connection, "alex@example.test", "Alex")

    def tearDown(self):
        self.connection.close()

    def test_returns_matching_user(self):
        self.assertEqual(
            find_user_by_email(self.connection, "alex@example.test"),
            {"id": 1, "email": "alex@example.test", "name": "Alex"},
        )

    def test_returns_none_when_user_is_missing(self):
        self.assertIsNone(find_user_by_email(self.connection, "missing@example.test"))

    def test_email_is_treated_as_data(self):
        self.assertIsNone(find_user_by_email(self.connection, "' OR 1=1 --"))


if __name__ == "__main__":
    unittest.main()
