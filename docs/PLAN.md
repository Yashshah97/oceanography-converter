# Architecture Plan

- `oceanography_converter/converter.py` — Contains the core logic for converting between different data formats
- `oceanography_converter/format_registry.py` — Registry of supported data formats and their conversion functions
- `oceanography_converter/tidal_data.py` — Module containing functions specific to tide data conversion
- `oceanography_converter/current_data.py` — Module containing functions specific to current data conversion
- `oceanography_converter/salinity_data.py` — Module containing functions specific to salinity data conversion
- `oceanography_converter/tests.py` — Contains unit tests for the format converter
