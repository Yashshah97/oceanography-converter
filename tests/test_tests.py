import unittest
from oceanography_converter import tests

class TestOceanographyConverterTests(unittest.TestCase):
    def test_test_conversion(self):
        suite = unittest.TestLoader().loadTestsFromModule(tests)
        self.assertTrue(hasattr(suite, 'test_conversion'))
        self.assertTrue(hasattr(suite, 'test_conversion_invalid_input'))

if __name__ == '__main__':
    unittest.main()
