"""Smoke tests for converter."""
import unittest

from oceanography_converter import converter


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(converter, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(converter) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
