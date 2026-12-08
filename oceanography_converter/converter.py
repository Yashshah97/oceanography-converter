"""
Oceanography Format Converter module.

This module contains the core logic for converting between different data formats.
"""

def convert_tide_data(data):
    """
    Convert tide data to a standard format.

    Args:
        data (dict): Tide data with keys 'time', 'value' and optional 'unit'.

    Returns:
        dict: Converted tide data in standard format.
    """
    return {
        'time': data['time'],
        'value': data['value'],
        'unit': data.get('unit')
    }

def convert_current_data(data):
    """
    Convert current data to a standard format.

    Args:
        data (dict): Current data with keys 'time', 'speed' and optional 'direction'.

    Returns:
        dict: Converted current data in standard format.
    """
    return {
        'time': data['time'],
        'speed': data['speed'],
        'direction': data.get('direction')
    }

def convert_salinity_data(data):
    """
    Convert salinity data to a standard format.

    Args:
        data (dict): Salinity data with keys 'time', 'value' and optional 'unit'.

    Returns:
        dict: Converted salinity data in standard format.
    """
    return {
        'time': data['time'],
        'value': data['value'],
        'unit': data.get('unit')
    }

def convert_data(data, from_format, to_format):
    """
    Convert data between different formats.

    Args:
        data (dict): Data to be converted.
        from_format (str): Format of the input data.
        to_format (str): Desired format of the output data.

    Returns:
        dict: Converted data in desired format.
    """
    if from_format == 'tide' and to_format == 'current':
        return convert_tide_data(data)
    elif from_format == 'current' and to_format == 'tide':
        # Note: This is a simplified example, actual conversion logic may be more complex
        return {'time': data['time'], 'value': 0.5 * (data['speed'] + data.get('direction', 0))}
    elif from_format == 'salinity' and to_format == 'tide':
        # Note: This is a simplified example, actual conversion logic may be more complex
        return convert_salinity_data(data)
    else:
        raise ValueError(f"Unsupported format conversion: {from_format} -> {to_format}")
