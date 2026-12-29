import unittest
from security_check import is_alert


class TestSecurityCheck(unittest.TestCase):

    def test_below_threshold(self):
        self.assertFalse(is_alert(4))

    def test_at_threshold(self):
        self.assertTrue(is_alert(5))

    def test_above_threshold(self):
        self.assertTrue(is_alert(6))


if __name__ == "__main__":
    unittest.main()
