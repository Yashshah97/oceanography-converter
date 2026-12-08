"""
Module containing functions specific to salinity data conversion.

This module provides a set of functions for converting between different formats
of salinity data. It is designed to be used as part of the Oceanography Format Converter.
"""

def convert_salinity_data(data, input_format, output_format):
    """
    Convert salinity data from one format to another.

    Args:
        data (list): The list of salinity values to convert.
        input_format (str): The format of the input data. Currently supports 'ppm' and 'psu'.
        output_format (str): The format to convert the data to. Currently supports 'ppm' and 'psu'.

    Returns:
        list: The converted list of salinity values.

    Raises:
        ValueError: If the input or output formats are not supported.
    """
    if input_format == 'ppm':
        # Convert ppm to psu
        if output_format == 'psu':
            return [value / 35.0 for value in data]
        elif output_format == 'ppm':
            return data
        else:
            raise ValueError("Unsupported output format")
    elif input_format == 'psu':
        # Convert psu to ppm
        if output_format == 'ppm':
            return [value * 35.0 for value in data]
        elif output_format == 'psu':
            return data
        else:
            raise ValueError("Unsupported output format")
    else:
        raise ValueError("Unsupported input format")

def test_convert_salinity_data():
    """
    Test the convert_salinity_data function.
    """
    data = [10.0, 20.0, 30.0]
    assert convert_salinity_data(data, 'ppm', 'psu') == [10/35.0, 20/35.0, 30/35.0]
    assert convert_salinity_data(data, 'psu', 'ppm') == [10*35.0, 20*35.0, 30*35.0]

if __name__ == "__main__":
    test_convert_salinity_data()
