import unittest
from oceanography_converter import current_data

class TestCurrentDataConverters(unittest.TestCase):

    def test_convert_current_data_to_csv(self):
        data = {'speed': 5, 'direction': 30}
        filename = 'test.csv'
        current_data.convert_current_data_to_csv(data, filename)
        with open(filename, 'r') as f:
            self.assertEqual(f.read(), "speed,5\ndirection,30")

    def test_convert_current_data_from_csv(self):
        data = {'speed': 5, 'direction': 30}
        filename = 'test.csv'
        current_data.convert_current_data_to_csv(data, filename)
        loaded_data = current_data.convert_current_data_from_csv(filename)
        self.assertEqual(loaded_data, data)

    def test_convert_current_data_to_json(self):
        data = {'speed': 5, 'direction': 30}
        json_string = current_data.convert_current_data_to_json(data)
        loaded_data = current_data.convert_current_data_from_json(json_string)
        self.assertEqual(loaded_data, data)

if __name__ == '__main__':
    unittest.main()
