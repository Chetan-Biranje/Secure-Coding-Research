"""Synthetic Android storage review decisions; does not inspect a device."""
import unittest


def storage_allowed(sensitivity, location, encryption_reviewed):
    if sensitivity not in {"public", "private", "secret"}:
        return False
    if sensitivity == "public":
        return location in {"app_private", "shared"}
    return location == "app_private" and encryption_reviewed is True

class MobileStorageTests(unittest.TestCase):
    def test_public(self):
        self.assertTrue(storage_allowed("public", "shared", False))
    def test_secret_shared_denied(self):
        self.assertFalse(storage_allowed("secret", "shared", True))
    def test_private_without_review(self):
        self.assertFalse(storage_allowed("private", "app_private", False))
    def test_private_reviewed(self):
        self.assertTrue(storage_allowed("private", "app_private", True))
