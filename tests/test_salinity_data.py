import unittest
from oceanography_converter import salinity_data

class TestSalinityData(unittest.TestCase):

    def test_convert_salinity_data_ppm_to_psu(self):
        data = [10.0, 20.0, 30.0]
        result = salinity_data.convert_salinity_data(data, 'ppm', 'psu')
        self.assertEqual(result, [10/35.0, 20/35.0, 30/35.0])

    def test_convert_salinity_data_psu_to_ppm(self):
        data = [10.0, 20.0, 30.0]
        result = salinity_data.convert_salinity_data(data, 'psu', 'ppm')
        self.assertEqual(result, [10*35.0, 20*35.0, 30*35.0])

    def test_convert_salinity_data_invalid_input_format(self):
        data = [10.0, 20.0, 30.0]
        with self.assertRaises(ValueError):
            salinity_data.convert_salinity_data(data, 'unknown', 'psu')

    def test_convert_salinity_data_invalid_output_format(self):
        data = [10.0, 20.0, 30.0]
        with self.assertRaises(ValueError):
            salinity_data.convert_salinity_data(data, 'ppm', 'unknown')

if __name__ == "__main__":
    unittest.main()
