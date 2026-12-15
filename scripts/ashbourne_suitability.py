# Residential Site Suitability Analysis – Ashbourne, Ireland
# Author: Victor Kola-Lawal
# MSc Geospatial Engineering and Data Management, TU Dublin
# Adapted from university-provided programming exercises.

import argparse
import os

parser = argparse.ArgumentParser(description="Ashbourne residential suitability, ArcGIS Pro + Spatial Analyst")
parser.add_argument("project_dir", help="Working copy containing data and Default.gdb")
parser.add_argument("aoi_name", help="Area identifier matching the input CSV and aoi_ feature class")
args = parser.parse_args()
project_dir = os.path.abspath(args.project_dir)
aoi_name = args.aoi_name
if not aoi_name.replace("_", "").isalnum():
    parser.error("Use letters, numbers and underscores only")

if not os.path.isdir(project_dir):
    parser.error("Project directory does not exist")
import arcpy
from arcpy.sa import *

sourced_dir = os.path.join(project_dir, "data", "sourced dataset")
flood_shp = os.path.join(sourced_dir,"OPW_Flood_Extents","esds_floodmap_ext_c_c_0010.shp")
stops_txt = os.path.join(sourced_dir,"GTFS_All","stops.txt")
dtm_csv = os.path.join(project_dir, "data", f"{aoi_name}.csv")

checked_out = False
try:
    # checks
    print("Starting: checks")

    if not os.path.isfile(flood_shp):
        raise FileNotFoundError(f"Cannot find the flood extents file: {flood_shp}")
    if not os.path.isfile(stops_txt):
        raise FileNotFoundError(f"Cannot find the bus stops file: {stops_txt}")

    if not os.path.isfile(dtm_csv):
        raise FileNotFoundError(dtm_csv)

    # environment
    print("Starting: environment")

    arcpy.env.workspace = os.path.join(project_dir, "data", f"{aoi_name.lower()}.gdb")
    arcpy.env.scratchWorkspace = os.path.join(project_dir,r"Default.gdb")
    arcpy.env.overwriteOutput = False

    if not arcpy.Exists(arcpy.env.workspace):
        raise FileNotFoundError(f"Cannot find the study geodatabase: {arcpy.env.workspace}")
    if not arcpy.Exists(f"aoi_{aoi_name}"):
        raise FileNotFoundError(f"Cannot find the study area layer: aoi_{aoi_name}")

    if not arcpy.Exists(arcpy.env.scratchWorkspace):
        raise FileNotFoundError("Default.gdb is required in the working copy")
    required = ("WATER_POLY", "WATER_SINGLE_STREAM_LINE", "BUILDING_POLY",
                "ARTIFICIAL_POLY", "WAY_POLY", "SITE_POLY", "VEGETATION_POLY",
                "LOCALE_POLY", "EXPOSED_POLY", "WAY_GDF1")
    missing = [name for name in required if not arcpy.Exists(name)]
    if missing:
        raise FileNotFoundError("Missing feature classes: " + ", ".join(missing))
    if arcpy.Exists("aoi_buffer_2km"):
        raise FileExistsError("Use a fresh working copy without previous outputs")
    if arcpy.CheckOutExtension("Spatial") != "CheckedOut":
        raise RuntimeError("Could not check out Spatial Analyst")
    checked_out = True

    ITM   = arcpy.SpatialReference (2157)
    WGS84 = arcpy.SpatialReference (4326)

    # sourced data
    print("Starting: sourced data")

    arcpy.analysis.PairwiseBuffer(f"aoi_{aoi_name}", "aoi_buffer_2km", "2000 Meters")
    arcpy.management.MakeFeatureLayer(flood_shp, "flood")

    arcpy.management.Project("flood", "flood_itm", ITM)
    arcpy.analysis.PairwiseClip("flood_itm", "aoi_buffer_2km", "CS1_Flood_Zone")

    print(arcpy.management.GetCount("CS1_Flood_Zone"))

    arcpy.management.XYTableToPoint(
        in_table=stops_txt,
        out_feature_class="bus_stops_raw",
        x_field="stop_lon",
        y_field="stop_lat",
        coordinate_system=WGS84)

    print(arcpy.ListTransformations(WGS84, ITM))

    arcpy.management.Project("bus_stops_raw", "bus_stops_itm", ITM)
    arcpy.analysis.PairwiseClip("bus_stops_itm", "aoi_buffer_2km", f"Bus_Stops_{aoi_name}")

    print(arcpy.management.GetCount(f"Bus_Stops_{aoi_name}"))

    arcpy.analysis.PairwiseBuffer(
        "WATER_POLY", "water_poly_20m", "20 Meters", "ALL")
    arcpy.analysis.PairwiseBuffer(
        "WATER_SINGLE_STREAM_LINE", "water_line_20m", "20 Meters", "ALL")

    arcpy.management.Merge(
        ["water_poly_20m", "water_line_20m"], "water_merged")
    arcpy.analysis.PairwiseDissolve("water_merged", "C2_Water_Buffer_20m")

    built = ["BUILDING_POLY", "ARTIFICIAL_POLY", "WAY_POLY"]

    arcpy.management.Merge(built, "built_merged")

    arcpy.analysis.PairwiseDissolve("built_merged", "C3_Built_Footprint_Exclusion")

    print(arcpy.management.GetCount("C3_Built_Footprint_Exclusion"))

    arcpy.management.MakeFeatureLayer("SITE_POLY", "site_lyr",
        "FORM_ID IN (338, 191, 164, 378)")

    arcpy.management.MakeFeatureLayer("VEGETATION_POLY", "veg_lyr",
        "FUNC_ID = 83 OR FUNC_ID = 213 OR (FUNC_ID >= 340 AND FUNC_ID <= 617)")

    arcpy.analysis.PairwiseBuffer("LOCALE_POLY", "locale_30m", "30 Meters", "ALL")

    arcpy.management.Merge(
        ["site_lyr", "veg_lyr", "locale_30m"], "C4_Heritage_Exclusion")

    arcpy.management.MakeFeatureLayer("VEGETATION_POLY", "eco_lyr",
        "FORM_ID = 45 Or FORM_ID = 95 Or FORM_ID = 110 Or FORM_ID = 238 Or FORM_ID = 447")

    arcpy.management.MakeFeatureLayer("EXPOSED_POLY", "quarry_lyr",
        "FORM_ID = 299")

    arcpy.management.Merge(["eco_lyr", "quarry_lyr"], "C5_Ecology_Exclusion")

    def extract(src, where, out):
        lyr = "tmp_" + out
        arcpy.management.MakeFeatureLayer(src, lyr, where)
        arcpy.management.CopyFeatures(lyr, out)
        arcpy.management.Delete(lyr)

    extract("BUILDING_POLY", "FUNC_ID = 376", "F3_Utility_Proxy_Homes")
    extract("BUILDING_POLY", "FORM_ID = 338", "F4_Schools")
    extract("BUILDING_POLY", "FUNC_ID = 637 Or FUNC_ID = 672", "F5_Commercial")

    outputs = [
        "CS1_Flood_Zone",
        f"Bus_Stops_{aoi_name}",
        "C2_Water_Buffer_20m",
        "C3_Built_Footprint_Exclusion",
        "C4_Heritage_Exclusion",
        "C5_Ecology_Exclusion",
        "F3_Utility_Proxy_Homes",
        "F4_Schools",
        "F5_Commercial",
    ]

    for fc in outputs:
        if not arcpy.Exists(fc):
            print(f"{fc:32} MISSING")
            continue
        n = int(arcpy.management.GetCount(fc)[0])
        epsg = arcpy.Describe(fc).spatialReference.factoryCode
        print(f"{fc:32} {n:>7} features   EPSG:{epsg}")


    ITM = arcpy.SpatialReference(2157, 5731)
    CELL = 10

    arcpy.env.outputCoordinateSystem = ITM
    arcpy.env.cellSize = CELL
    arcpy.env.extent = f"aoi_{aoi_name}"

    print(arcpy.env.cellSize, arcpy.env.extent)

    arcpy.management.XYTableToPoint(
        in_table=dtm_csv,
        out_feature_class="dtm_points",
        x_field="X",
        y_field="Y",
        z_field="Z",
        coordinate_system=ITM)

    print(arcpy.management.GetCount("dtm_points"))

    out_surface_raster = arcpy.sa.TopoToRaster(
        topo_input="dtm_points Z PointElevation",
        cell_size=10,
        extent='',
        Margin=20,
        minimum_z_value=None,
        maximum_z_value=None,
        enforce="ENFORCE",
        data_type="SPOT",
        maximum_iterations=20,
        roughness_penalty=None,
        discrete_error_factor=1,
        vertical_standard_error=0,
        tolerance_1=0,
        tolerance_2=200,
        out_stream_features=None,
        out_sink_features=None,
        out_diagnostic_file=None,
        out_parameter_file=None,
        profile_penalty=None,
        out_residual_feature=None,
        out_stream_cliff_error_feature=None,
        out_contour_error_feature=None
    )

    out_surface_raster.save("DTM_10m")
    arcpy.env.snapRaster = "DTM_10m"

    slope = Slope("DTM_10m", "DEGREE")
    slope.save("Slope_Deg")

    # constraints
    print("Starting: constraints")

    constraints = {
        "C2_Water_Buffer_20m":            "Water_Buf_Ras",
        "C3_Built_Footprint_Exclusion":  "Built_Ras",
        "C4_Heritage_Exclusion":         "Heritage_Ras",
        "C5_Ecology_Exclusion":          "Ecology_Ras",
        "CS1_Flood_Zone":                "Flood_Ras",
    }

    for fc, out in constraints.items():
        arcpy.conversion.PolygonToRaster(
            in_features=fc,
            value_field="OBJECTID",
            out_rasterdataset=out,
            cell_assignment="CELL_CENTER",
            cellsize=CELL)

    # factors
    print("Starting: factors")

    factors = {
        "WAY_GDF1":                 "Dist_Roads",
        "F3_Utility_Proxy_Homes":   "Dist_Utility",
        "F4_Schools":               "Dist_Schools",
        "F5_Commercial":            "Dist_Commercial",
        "WATER_POLY":               "Dist_Water",
        f"Bus_Stops_{aoi_name}":    "Dist_Bus_Stops",
    }

    for fc, out in factors.items():
        arcpy.env.extent = "aoi_buffer_2km"
        dist = EucDistance(fc, cell_size=CELL)
        arcpy.env.extent = f"aoi_{aoi_name}"
        ExtractByMask(dist, f"aoi_{aoi_name}").save(out)


    outputs = ["DTM_10m", "Slope_Deg"] + list(constraints.values()) + list(factors.values())

    for name in outputs:
        if not arcpy.Exists(name):
            print(f"{name:20} MISSING")
            continue
        r = arcpy.Raster(name)
        nodata = int(arcpy.management.GetRasterProperties(name, "ALLNODATA")[0])

        lo = f"{r.minimum:>10.2f}" if r.minimum is not None else f"{'None':>10}"
        hi = f"{r.maximum:>10.2f}" if r.maximum is not None else f"{'None':>10}"
        print(f"{name:20} {r.height:>5} x {r.width:<5} cell {r.meanCellWidth:g}   "
              f"EPSG:{r.spatialReference.factoryCode}   "
              f"min {lo}   max {hi}   all NoData: {bool(nodata)}")

    # constraints
    print("Starting: constraints")

    c1 = Con(Raster("Slope_Deg") < 5, 1, 0)
    c1.save("Bool_C1_Slope")

    constraints = {
        "C2":"Water_Buf_Ras",
        "C3":"Built_Ras",
        "C4":"Heritage_Ras",
        "C5": "Ecology_Ras",
        "CS1":"Flood_Ras",
    }

    bools = {"C1":c1}
    for key, ras in constraints.items():
            bools[key] = Con(IsNull(Raster(ras)),1,0)
            bools[key].save(f"Bool_{key}")

    res_mask = Con((bools["C1"] == 1) & (bools["C2"] == 1) & (bools["C3"] == 1)
    & (bools["C4"] == 1) & (bools["C5"] == 1) & (bools["CS1"] == 1), 1, 0)
    res_mask.save("Restriction_Mask")

    # factors
    print("Starting: factors")

    BIG = 1000000

    factors = {
        "F1": ("Slope_Deg", "F1_Slope_Rc",
            [[0, 2, 5], [2, 4, 4], [4, 6, 3], [6, 8, 2], [8, 11.643004, 1]]),
        "F2": ("Dist_Roads", "F2_Roads_Rc",
            [[0, 150, 5], [150, 300, 4], [300, 600, 3], [600, 1000, 2], [1000, BIG, 1]]),
        "F3": ("Dist_Utility", "F3_Utility_Rc",
            [[0, 50, 5], [50, 100, 4], [100, 200, 3], [200, 400, 2], [400, BIG, 1]]),
        "F4": ("Dist_Schools", "F4_Schools_Rc",
            [[0, 800, 5], [800, 1600, 4], [1600, 2500, 3], [2500, 4000, 2], [4000, BIG, 1]]),
        "F5": ("Dist_Commercial", "F5_Commercial_Rc",
            [[0, 400, 5], [400, 800, 4], [800, 1500, 3], [1500, 2500, 2], [2500, BIG, 1]]),
        "F6": ("Dist_Water", "F6_Water_Rc",
            [[0, 50, 1], [50, 100, 2], [100, 200, 3], [200, 400, 4], [400, BIG, 5]]),
        "FS2": ("Dist_Bus_Stops", "FS2_Bus_Rc",
            [[0, 300, 5], [300, 600, 4], [600, 1000, 3], [1000, 1500, 2], [1500, BIG, 1]]),
    }

    scores = {}
    for key, (src, out, table) in factors.items():
        scores[key] = Reclassify(src, "Value", RemapRange(table), "NODATA")
        scores[key].save(out)

    # weighted sum and mask
    print("Starting: weighted sum and mask")

    weights = {"F1": 0.15, "F2": 0.15, "F3": 0.15, "F4": 0.15, "F5": 0.15,
               "F6": 0.15, "FS2": 0.10}

    w_total = sum(weights.values())
    print(f"sum of weights: {w_total:.2f}")
    if abs(w_total - 1.0) >= 1e-9:
        raise ValueError("Weights must sum to 1.00")

    raw_suit = None
    for key, w in weights.items():
        term = scores[key] * w
        raw_suit = term if raw_suit is None else raw_suit + term
    raw_suit.save("Raw_Suitability")

    final_suit = SetNull(res_mask == 0, raw_suit)
    final_suit.save("Masked_Suitability")

    classes = RemapRange([[0, 1.8, 1], [1.8, 2.6, 2],[2.6, 3.4, 3],[3.4, 4.2, 4],[4.2, 6, 5],])

    classified = Reclassify(final_suit, "Value", classes, "NODATA")
    classified.save(f"{aoi_name}_Residential_Suitability_Final")

    # report
    print("Starting: report")

    outputs = ["Restriction_Mask", "Raw_Suitability", "Masked_Suitability",
        f"{aoi_name}_Residential_Suitability_Final"]

    for name in outputs:
        if not arcpy.Exists(name):
            print(f"{name:34} MISSING")
            continue
        r = arcpy.Raster(name)
        print(f"{name:34} {r.height:>5} x {r.width:<5} cell {r.meanCellWidth:g}   "
              f"EPSG:{r.spatialReference.factoryCode}   "
              f"min {r.minimum:>6.2f}   max {r.maximum:>6.2f}   mean {r.mean:>6.2f}")

    labels = {1: "Very Low", 2: "Low", 3: "Moderate", 4: "High", 5: "Very High"}
    final_name = f"{aoi_name}_Residential_Suitability_Final"
    with arcpy.da.SearchCursor(final_name, ["Value", "Count"]) as cur:
        for value, count in cur:
            print(f"class {int(value)} {labels[int(value)]:10} {int(count):>8} cells   {count / 100:>9.2f} ha")



except Exception as error:
    print(f"ERROR: {error}")
    raise
finally:
    if checked_out:
        arcpy.CheckInExtension("Spatial")
