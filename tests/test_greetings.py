import unittest

from greetings import greet


class TestGreet(unittest.TestCase):
    def test_greet_returns_hello_message(self):
        self.assertEqual(greet("World"), "Hello, World!")

    def test_greet_rejects_empty_name(self):
        with self.assertRaises(ValueError):
            greet("")

    def test_greet_rejects_whitespace_only_name(self):
        with self.assertRaises(ValueError):
            greet("   ")


if __name__ == "__main__":
    unittest.main()
