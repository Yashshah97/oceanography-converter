import unittest
from oceanography_converter import tidal_data

class TestTidalData(unittest.TestCase):
    def test_convert_tide_data_to_csv(self):
        tide_data = {'date': '2022-01-01', 'value': 1.0}
        csv_string = tidal_data.convert_tide_data_to_csv(tide_data)
        self.assertEqual(csv_string, "Date,Value\n2022-01-01,1.0\n")

    def test_convert_tide_data_from_csv(self):
        csv_string = "Date,Value\n2022-01-01,1.0\n"
        tide_data = tidal_data.convert_tide_data_from_csv(csv_string)
        self.assertEqual(tide_data, [{'date': '2022-01-01', 'value': 1.0}])

    def test_convert_tide_data_to_json(self):
        tide_data = {'date': '2022-01-01', 'value': 1.0}
        json_string = tidal_data.convert_tide_data_to_json(tide_data)
        self.assertEqual(json_string, '{"date": "2022-01-01", "value": 1.0}')

    def test_convert_tide_data_from_json(self):
        json_string = '{"date": "2022-01-01", "value": 1.0}'
        tide_data = tidal_data.convert_tide_data_from_json(json_string)
        self.assertEqual(tide_data, {'date': '2022-01-01', 'value': 1.0})

if __name__ == '__main__':
    unittest.main()
