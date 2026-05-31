"""Basic tests for synthetic data utilities and in‑memory DB setup."""

import unittest
from tests.utils.data import create_test_user, create_test_document

class TestSyntheticData(unittest.TestCase):
    def test_create_test_user(self):
        user = create_test_user()
        self.assertIsInstance(user, dict)
        self.assertEqual(user["username"], "test_user")
        self.assertTrue(user["is_active"])

    def test_create_test_document(self):
        doc = create_test_document()
        self.assertIsInstance(doc, dict)
        self.assertIn("title", doc)
        self.assertEqual(doc["owner_id"], 1)

if __name__ == "__main__":
    unittest.main()
