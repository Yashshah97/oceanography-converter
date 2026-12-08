import unittest
from oceanography_converter import converter

class TestConverter(unittest.TestCase):
    def test_convert_tide_data(self):
        data = {'time': '2022-01-01', 'value': 1, 'unit': 'm'}
        result = converter.convert_tide_data(data)
        self.assertEqual(result, {'time': '2022-01-01', 'value': 1, 'unit': 'm'})

    def test_convert_current_data(self):
        data = {'time': '2022-01-01', 'speed': 5}
        result = converter.convert_current_data(data)
        self.assertEqual(result, {'time': '2022-01-01', 'speed': 5})

    def test_convert_salinity_data(self):
        data = {'time': '2022-01-01', 'value': 1, 'unit': 'psu'}
        result = converter.convert_salinity_data(data)
        self.assertEqual(result, {'time': '2022-01-01', 'value': 1, 'unit': 'psu'})

    def test_convert_data_tide_to_current(self):
        data = {'time': '2022-01-01', 'value': 10}
        result = converter.convert_data(data, 'tide', 'current')
        self.assertEqual(result, {'time': '2022-01-01', 'speed': 0})

    def test_convert_data_current_to_tide(self):
        data = {'time': '2022-01-01', 'speed': 5}
        result = converter.convert_data(data, 'current', 'tide')
        self.assertEqual(result, {'time': '2022-01-01', 'value': 2.5})

if __name__ == '__main__':
    unittest.main()
