import unittest
from contacts_manager import (
    validate_name,
    validate_phone,
    validate_group
)

class TestContactManager(unittest.TestCase):

    # -----------------------------
    # Name Validation Tests
    # -----------------------------
    def test_valid_name(self):
        self.assertEqual(validate_name("john doe"), "John Doe")

    def test_invalid_name_with_numbers(self):
        self.assertIsNone(validate_name("John123"))

    def test_empty_name(self):
        self.assertIsNone(validate_name(""))

    # -----------------------------
    # Phone Validation Tests
    # -----------------------------
    def test_valid_phone(self):
        self.assertEqual(validate_phone("9876543210"), "9876543210")

    def test_phone_with_special_characters(self):
        self.assertEqual(validate_phone("(987) 654-3210"), "9876543210")

    def test_invalid_phone_less_digits(self):
        self.assertIsNone(validate_phone("12345"))

    def test_invalid_phone_more_digits(self):
        self.assertIsNone(validate_phone("1234567890123"))

    # -----------------------------
    # Group Validation Tests
    # -----------------------------
    def test_valid_group(self):
        self.assertEqual(validate_group("friends"), "Friends")

    def test_invalid_group(self):
        self.assertIsNone(validate_group("Office"))

    # -----------------------------
    # Integration-style Test
    # -----------------------------
    def test_add_contact_structure(self):
        contacts = {}

        name = validate_name("Alice")
        phone = validate_phone("9998887776")
        group = validate_group("Work")

        contacts[name] = {
            "phone": phone,
            "email": "alice@example.com",
            "address": "Some Street",
            "group": group,
            "last_updated": "2026-01-01T10:00:00"
        }

        self.assertIn("Alice", contacts)
        self.assertEqual(contacts["Alice"]["phone"], "9998887776")
        self.assertEqual(contacts["Alice"]["group"], "Work")


if __name__ == "__main__":
    unittest.main()
