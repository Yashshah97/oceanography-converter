"""
Format registry for oceanography data.

This module contains a registry of supported data formats and their conversion functions.
"""

class FormatRegistry:
    """
    Registry of supported data formats and their conversion functions.
    """

    def __init__(self):
        self.formats = {}

    def register_format(self, name, converter):
        """
        Register a new format with its conversion function.

        :param str name: Name of the format
        :param callable converter: Conversion function
        """
        self.formats[name] = converter

    def get_converter(self, name):
        """
        Get the conversion function for a given format.

        :param str name: Name of the format
        :return: Conversion function or None if not found
        """
        return self.formats.get(name)

# Create and register some common formats
registry = FormatRegistry()

def convert_tide_data(data):
    # TO DO: implement tide data conversion logic
    pass

def convert_current_data(data):
    # TO DO: implement current data conversion logic
    pass

def convert_salinity_data(data):
    # TO DO: implement salinity data conversion logic
    pass

registry.register_format('tide', lambda x: convert_tide_data(x))
registry.register_format('current', lambda x: convert_current_data(x))
registry.register_format('salinity', lambda x: convert_salinity_data(x))

# Expose the registry as a module attribute
format_registry = registry
