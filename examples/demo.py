"""Demo for Oceanography Format Converter."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import oceanography_converter

print("Oceanography Format Converter", "v" + oceanography_converter.__version__)
print("modules:", [m for m in dir(oceanography_converter) if not m.startswith('_')])
