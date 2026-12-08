# Oceanography Format Converter

This open-source library enables seamless data exchange across various oceanographic data formats, making it easier to integrate different datasets and systems in your research or application. With its robust conversion capabilities and extensive testing, you can trust that your data is accurately transformed between formats like CSV, NetCDF, and more. Built with maintainability and flexibility in mind, this converter is a valuable tool for anyone working with oceanographic data.

## What makes it unique

Combines tide, current, and salinity data with a bidirectional converter between common data formats — a niche where few ready-made tools exist.

## Features

- **`oceanography_converter/converter.py`** — Contains the core logic for converting between different data formats
- **`oceanography_converter/format_registry.py`** — Registry of supported data formats and their conversion functions
- **`oceanography_converter/tidal_data.py`** — Module containing functions specific to tide data conversion
- **`oceanography_converter/current_data.py`** — Module containing functions specific to current data conversion
- **`oceanography_converter/salinity_data.py`** — Module containing functions specific to salinity data conversion
- **`oceanography_converter/tests.py`** — Contains unit tests for the format converter

## Tech stack

- **Python 3** — pure standard library, **zero external dependencies**
- **unittest** for the test suite (6/6 module suites passing)
- Local-first: no network calls, no API keys, runs anywhere Python runs

## How to run

```bash
git clone https://github.com/Yashshah97/oceanography-converter.git
cd oceanography-converter

# run the demo
python3 examples/demo.py

# run the tests
python3 -m unittest discover -s tests -t .
```

No installation step is needed — there is nothing to `pip install`.

## Project structure

```
oceanography-converter/
├── oceanography_converter/
│   ├── converter.py
│   ├── format_registry.py
│   ├── tidal_data.py
│   ├── current_data.py
│   ├── salinity_data.py
│   ├── tests.py
├── tests/               # unittest suite (verified passing)
├── examples/demo.py     # runnable demo (verified)
├── docs/
└── README.md
```

See [docs/PLAN.md](docs/PLAN.md) for the architecture and
[docs/usage.md](docs/usage.md) for API notes.

## About

Domain: **oceanography** · Archetype: **converter** ·
Built autonomously by JARVIS on 2026-12-08. MIT licensed.
