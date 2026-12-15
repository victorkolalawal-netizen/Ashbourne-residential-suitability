# Ashbourne housing suitability | Victor Kola-Lawal
This Python example reproduces the area reporting step of my TU Dublin GIS project using aggregated ArcPy results. No source geodata is required.

## Run with Python 3.9 or later
Open a terminal in the scripts folder and run:

    python areas.py
    python -m unittest -v

Each 10 m cell represents 0.01 ha. The five classes range from Very Low to Very High. The input excludes NoData. Expected output is 7,337.88 ha classified and 2,887.42 ha in classes 4 and 5 combined. The ModelBuilder baseline used a different flood exclusion rule.

## Optional ArcGIS Pro workflow
Run in the ArcGIS Pro Python environment with your own projected integer raster in metres, a built attribute table and a new output filename:

    python class_areas.py suitability.tif results.csv

This exports individual class areas for the raster's actual cell size. The standalone areas.py example assumes 10 m cells. Tests cover the standalone example only. ArcPy execution requires ArcGIS Pro and has not been tested here.

## How a cell receives a score

    python scoring.py

The sample uses synthetic ratings and the baseline weights from my ArcPy workflow. Roads, slope, existing homes (a utility proxy), schools, commercial services and water each carry 15%. Bus stops carry 10%. Excluded cells and missing ratings return None. Class upper bounds are 1.8, 2.6, 3.4, 4.2 and 5. The example returns class 4.

## Interpreting the evidence
- ModelBuilder classified 7,032.51 ha. Giving roads and bus stops more weight moved 11.26% of classified cells to another class. The combined High and Very High area fell by 148.03 ha.
- GeoHive GZT Current Plan zoning was withheld from scoring. Of 56.29 ha in eight A2 zones, 37.73 ha scored High or Very High. The remaining area had no score. This is spatial overlap, not an accuracy estimate.
- Both implementations searched 2 km beyond the boundary. ModelBuilder also applied a separate 2 km flood setback. The ArcPy results must be reported separately.

## Scope
This portfolio adaptation demonstrates scoring and reporting. It does not redistribute the full TU Dublin assignment, lecturer code or source geodatabases. The standalone examples use Python's standard library. The ArcGIS exporter is optional. Original analysis by Victor Kola-Lawal. Portfolio examples prepared with AI assistance.
