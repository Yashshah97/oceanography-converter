"""Smoke tests for tidal_data."""
import unittest

from oceanography_converter import tidal_data


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(tidal_data, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(tidal_data) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
