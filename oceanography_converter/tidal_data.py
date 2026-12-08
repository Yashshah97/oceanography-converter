"""
Module containing functions specific to tide data conversion.

This module contains functions for converting tide data between different formats.
"""

def convert_tide_data_to_csv(tide_data):
    """
    Convert tide data into a CSV string.

    Args:
        tide_data (dict): Tide data in the format {'date': 'YYYY-MM-DD', 'value': 1.0}

    Returns:
        str: A CSV string representing the tide data.
    """
    csv_data = "Date,Value\n"
    for date, value in tide_data.items():
        csv_data += f"{date},{value}\n"
    return csv_data

def convert_tide_data_from_csv(csv_string):
    """
    Convert a CSV string into tide data.

    Args:
        csv_string (str): A CSV string representing the tide data.

    Returns:
        dict: Tide data in the format {'date': 'YYYY-MM-DD', 'value': 1.0}
    """
    lines = csv_string.split('\n')
    headers = [header.strip() for header in lines[0].split(',')]
    data = []
    for line in lines[1:]:
        values = [value.strip() for value in line.split(',')]
        if len(values) == 2:
            date, value = values
            data.append({'date': date, 'value': float(value)})
    return data

def convert_tide_data_to_json(tide_data):
    """
    Convert tide data into a JSON string.

    Args:
        tide_data (dict): Tide data in the format {'date': 'YYYY-MM-DD', 'value': 1.0}

    Returns:
        str: A JSON string representing the tide data.
    """
    import json
    return json.dumps(tide_data)

def convert_tide_data_from_json(json_string):
    """
    Convert a JSON string into tide data.

    Args:
        json_string (str): A JSON string representing the tide data.

    Returns:
        dict: Tide data in the format {'date': 'YYYY-MM-DD', 'value': 1.0}
    """
    import json
    return json.loads(json_string)
