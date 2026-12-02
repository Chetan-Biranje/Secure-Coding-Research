"""New synthetic lab: parameterized SQLite lookups against in-memory fixtures."""
import sqlite3
import unittest


def find_user(db, name):
    return db.execute("SELECT name FROM users WHERE name = ?", (name,)).fetchall()

class QueryTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.execute("CREATE TABLE users (name TEXT)")
        self.db.executemany("INSERT INTO users VALUES (?)", [("alice",), ("bob",), ("O'Reilly",)])
    def test_exact_match(self):
        self.assertEqual(find_user(self.db, "alice"), [("alice",)])
    def test_literal_quote(self):
        self.assertEqual(find_user(self.db, "O'Reilly"), [("O'Reilly",)])
    def test_unknown(self):
        self.assertEqual(find_user(self.db, "unknown"), [])
    def test_null(self):
        self.assertEqual(find_user(self.db, None), [])

if __name__ == "__main__":
    unittest.main()
