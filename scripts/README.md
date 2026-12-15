# Python and ArcPy Scripts

This directory contains Python scripts demonstrating selected
components of the Ashbourne residential suitability analysis.

## Scripts

| File | Purpose |
|---|---|
| scoring.py | Weighted suitability scoring and classification |
| areas.py | Calculation of suitability class areas |
| class_areas.py | ArcPy raster statistics extraction |
| counts.csv | Classified raster cell counts |
| test_areas.py | Automated area calculation tests |
| test_scoring.py | Automated scoring validation tests |

## Requirements

- Python 3.9 or later
- ArcGIS Pro and ArcPy for raster extraction

## Execution

Run the following commands from this directory:

    python scoring.py
    python areas.py
    python -m unittest -v

## Author

Victor Kola-Lawal
MSc Geospatial Engineering and Data Management
Technological University Dublin
