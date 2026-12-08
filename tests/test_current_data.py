"""Smoke tests for current_data."""
import unittest

from oceanography_converter import current_data


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(current_data, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(current_data) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
