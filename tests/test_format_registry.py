import unittest
from oceanography_converter import format_registry

class TestFormatRegistry(unittest.TestCase):

    def test_format_registry_creation(self):
        registry = format_registry.FormatRegistry()
        self.assertEqual(registry.formats, {})

    def test_register_format(self):
        registry = format_registry.FormatRegistry()
        registry.register_format('tide', lambda x: None)
        self.assertIn('tide', registry.formats)

    def test_get_converter(self):
        registry = format_registry.FormatRegistry()
        registry.register_format('tide', lambda x: None)
        self.assertIsNotNone(registry.get_converter('tide'))

if __name__ == '__main__':
    unittest.main()
