"""
Module containing functions specific to current data conversion.

This module provides bidirectional converters between common data formats for
current data. It is designed to be used in conjunction with the `oceanography_converter` package.
"""

def convert_current_data_to_csv(current_data, filename):
    """
    Convert current data to CSV format and save it to a file.

    Args:
        current_data (dict): Dictionary containing current data.
        filename (str): Name of the output file.

    Returns:
        None
    """
    with open(filename, 'w') as f:
        for key in sorted(current_data.keys()):
            f.write(f"{key},{current_data[key]}\n")

def convert_current_data_from_csv(filename):
    """
    Convert current data from CSV format read from a file.

    Args:
        filename (str): Name of the input file.

    Returns:
        dict: Dictionary containing converted current data.
    """
    with open(filename, 'r') as f:
        lines = [line.strip().split(',') for line in f.readlines()]
    return {key: value for key, value in lines}

def convert_current_data_to_json(current_data):
    """
    Convert current data to JSON format.

    Args:
        current_data (dict): Dictionary containing current data.

    Returns:
        str: String representation of the converted current data in JSON format.
    """
    import json
    return json.dumps(current_data)

def convert_current_data_from_json(json_string):
    """
    Convert current data from JSON format read from a string.

    Args:
        json_string (str): String containing JSON formatted current data.

    Returns:
        dict: Dictionary containing converted current data.
    """
    import json
    return json.loads(json_string)
