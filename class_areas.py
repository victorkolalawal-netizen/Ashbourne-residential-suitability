"""Export class areas for a projected, metre-based integer raster with a built attribute table."""
import csv
import sys
import arcpy

def export(source, output):
    raster = arcpy.Raster(source)
    sr = raster.spatialReference
    if sr.type != "Projected" or sr.metersPerUnit != 1 or not raster.isInteger:
        raise ValueError("Supply a projected integer raster in metres")
    area = raster.meanCellWidth * raster.meanCellHeight / 10000
    with arcpy.da.SearchCursor(source, ["Value", "Count"]) as rows:
        counts = dict(rows)
    if not counts or not set(counts).issubset(range(1, 6)):
        raise ValueError("Expected classes 1 through 5")
    with open(output, "x", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["class", "cells", "hectares"])
        for code in range(1, 6):
            n = counts.get(code, 0)
            writer.writerow([code, n, round(n * area, 6)])

if __name__ == "__main__":
    export(*sys.argv[1:])
