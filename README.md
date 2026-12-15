# Residential Site Suitability Analysis | Ashbourne, Ireland

**GIS • Spatial Data Management • Geospatial Automation • Multi-Criteria Decision Analysis**

**Author:** Victor Oluwatimileyin Kola-Lawal  
**Institution:** Technological University Dublin  
**Programme:** MSc Geospatial Engineering and Data Management  
**Location:** Ashbourne, County Meath, Ireland

---

## Project Portfolio

[![View Portfolio](https://img.shields.io/badge/View_Project_Portfolio-PDF-00796B?style=for-the-badge&logo=adobeacrobatreader)](Ashbourne-Portfolio.pdf)

[Download PDF Portfolio](Ashbourne-Portfolio.pdf?raw=true)

[Explore Python Scripts](scripts/) | [View GIS Maps](maps/) | [ModelBuilder Workflow](ashbourne-modelbuilder.svg)

## 1. Project Overview

This project investigates the spatial suitability of land for potential residential development across a 100 km² study area in Ashbourne, County Meath, Ireland.

The project integrates environmental, topographical, infrastructural and accessibility datasets within a GIS-based multi-criteria decision analysis framework to identify and rank land for further residential development investigation.

The analysis was implemented through three approaches:

- Manual geoprocessing in ArcGIS Pro
- Automated geoprocessing using ArcGIS ModelBuilder
- Programmatic automation using Python and ArcPy

The project demonstrates the application of geospatial technology to sustainable development, infrastructure planning and evidence-based decision-making.

### Baseline Residential Suitability Map

![Baseline Residential Suitability Map](maps/baseline.png)

*Figure 1. Baseline residential suitability classification across the 100 km² Ashbourne study area, generated using ArcGIS Pro and Spatial Analyst.*

## 2. Key Project Results

| Metric | Result |
|---|---:|
| Study area | 100 km² |
| Elevation points processed | 1,000,000 |
| Raster resolution | 10 m |
| Exclusion criteria | 6 |
| Weighted suitability factors | 7 |
| Residential suitability classes | 5 |
| Sensitivity analysis — cells changing class | 11.26% |
| A2 residential zoning polygons assessed | 8 |
| Zoned area classified High or Very High | 67% |
| Estimated ModelBuilder processing time reduction | 97% |
| Estimated Python processing time reduction | 99% |

---

## 3. Technologies and Tools

| Technology | Application |
|---|---|
| ArcGIS Pro | Spatial analysis and cartographic production |
| ArcGIS Spatial Analyst | Raster processing and suitability modelling |
| ArcGIS ModelBuilder | Geoprocessing workflow automation |
| Python | Programming and workflow automation |
| ArcPy | Automated vector and raster geoprocessing |
| SQL | Attribute queries and feature extraction |
| File Geodatabases | Spatial data storage and management |
| PyCharm | Python development and debugging |
| ArcGIS 3D Scenes | Terrain and suitability visualisation |

---

## 4. Data Sources

| Dataset | Source | Application |
|---|---|---|
| PRIME2 / DLM Core | Tailte Éireann | Landscape and infrastructure features |
| Elevation points | Tailte Éireann | Terrain surface generation |
| SRTM-derived elevation raster | Supplied academic dataset | Elevation comparison and quality assessment |
| Flood extents | Office of Public Works (OPW) | Flood risk screening |
| GTFS bus stops | National Transport Authority (NTA) | Public transport proximity |
| GZT Current Plan zoning | GeoHive | Independent spatial comparison |

### Coordinate Reference Systems

- WGS 84 (EPSG:4326)
- Irish Transverse Mercator (EPSG:2157)
- Irish Grid (EPSG:29902)

The primary projected coordinate reference system used for spatial analysis was Irish Transverse Mercator.

---

## 5. Spatial Data Management and Quality Assurance

A preliminary spatial data audit was undertaken to determine the fitness of the supplied datasets for residential suitability analysis.

The assessment included:

- Geodatabase structures and attribute domains
- Coordinate reference systems and transformations
- Spatial resolution and geographical extent
- Geometry integrity and feature completeness
- Metadata availability and limitations
- Elevation dataset comparison
- Raster alignment and cell size consistency
- Identification of potential sources of spatial uncertainty

An SRTM-derived elevation raster was compared against a terrain surface generated from Tailte Éireann elevation points.

The implications of unresolved data quality issues were documented before undertaking the suitability assessment.

---

## 6. Geospatial Methodology

The suitability model combined six Boolean exclusion criteria and seven weighted suitability factors.

### Workflow

| Stage | Geoprocessing Operations | Output |
|---|---|---|
| 01. Data Acquisition | Collection of vector, raster and elevation datasets | Source datasets |
| 02. Data Quality Assessment | Geometry validation, metadata assessment and CRS verification | Evaluated datasets |
| 03. Data Preparation | Coordinate transformations, buffering, clipping and feature extraction | Standardised spatial datasets |
| 04. Terrain Modelling | Topo to Raster interpolation and slope generation | 10 m terrain and slope rasters |
| 05. Constraint Modelling | Boolean raster operations and exclusion masking | Combined constraint mask |
| 06. Proximity Analysis | Euclidean distance calculations | Distance rasters |
| 07. Reclassification | Standardisation of factor scores onto a 1–5 scale | Reclassified suitability factors |
| 08. Weighted Analysis | Weighted multi-criteria analysis and raster map algebra | Weighted suitability surface |
| 09. Final Classification | Constraint masking and raster classification | Five residential suitability classes |
| 10. Sensitivity Analysis | Alternative factor weighting and spatial comparison | Classification change statistics |
| 11. Zoning Comparison | Comparison with GeoHive A2 residential zoning polygons | Spatial overlap statistics |
| 12. Visualisation and Reporting | Cartographic production, 3D visualisation and technical reporting | Maps and project documentation |

### 6.1 Exclusion Criteria

| Code | Constraint |
|---|---|
| C1 | Steep slopes |
| C2 | Watercourse protection buffers |
| C3 | Existing built footprint |
| C4 | Heritage features |
| C5 | Ecological features |
| CS1 | Flood risk areas |

Boolean raster masking was used to exclude land affected by the specified constraints.

### 6.2 Weighted Suitability Factors

| Factor | Baseline Weight |
|---|---:|
| Slope | 15% |
| Proximity to roads | 15% |
| Proximity to existing residential properties | 15% |
| Proximity to schools | 15% |
| Proximity to commercial services | 15% |
| Proximity to watercourses | 15% |
| Proximity to bus stops | 10% |
| **Total** | **100%** |

Existing residential properties were used as a proxy for potential utility access.

### 6.3 Raster Processing

- Generated a 10 m terrain surface using Topo to Raster interpolation.
- Derived slope from the terrain surface.
- Calculated Euclidean distances to relevant infrastructure and services.
- Applied a 2 km search buffer to reduce boundary effects.
- Standardised raster cell size, processing extent and alignment.
- Reclassified suitability factors onto a common 1–5 scale.
- Applied weighted scoring and Boolean constraint masking.

### 6.4 Final Suitability Classification

| Class | Suitability |
|---|---|
| 1 | Very Low |
| 2 | Low |
| 3 | Moderate |
| 4 | High |
| 5 | Very High |

Excluded areas and locations with insufficient input data were represented as NoData.

---
### 6.5 Three-Dimensional Suitability Visualisation

A three-dimensional representation of the baseline residential
suitability model was developed in ArcGIS Pro to visualise the
spatial distribution of suitability classes across the Ashbourne
study area.

![3D Residential Suitability Visualisation](Ashbourne_Baseline_3D.png)

*Three-dimensional visualisation of the baseline residential
suitability model across Ashbourne, County Meath.*

## 7. ArcGIS ModelBuilder Automation

A reproducible geoprocessing workflow was developed using ArcGIS ModelBuilder to automate spatial data preparation, constraint generation, raster processing and residential suitability classification.

The workflow incorporated:

- Coordinate transformations
- Attribute-based feature extraction
- Buffering and clipping
- Merging and dissolving
- Terrain interpolation
- Euclidean distance calculations
- Raster reclassification
- Weighted suitability analysis
- Boolean constraint masking

The automated workflow reduced estimated processing time from approximately six hours to ten minutes.

---

### ModelBuilder Workflow Diagram

The following diagram illustrates the automated geoprocessing
workflow developed in ArcGIS Pro ModelBuilder, covering source
data preparation, terrain modelling, constraint generation,
proximity analysis, weighted scoring and final raster classification.

![ArcGIS ModelBuilder Workflow](ashbourne-modelbuilder.svg)

[View full-resolution ModelBuilder workflow](ashbourne-modelbuilder.svg)

*Automated residential site suitability modelling workflow developed
using ArcGIS Pro ModelBuilder and Spatial Analyst.*

## 8. Python and ArcPy Automation

A single Python script was developed to automate the residential suitability workflow from source data preparation to the final classified suitability raster.

### Complete ArcPy Automation Workflow

[View the complete Python and ArcPy script](scripts/ashbourne_suitability.py)

The complete workflow automates geospatial data preparation,
coordinate transformations, vector and raster processing,
terrain interpolation, proximity analysis, Boolean constraint
masking, weighted suitability scoring and final classification.

The script incorporates configurable input paths, data validation,
exception handling and automated output reporting.

#### Software Requirements

- ArcGIS Pro
- Python (arcgispro-py3 environment)
- ArcPy
- Spatial Analyst extension
- Compatible source datasets and geodatabase structure

The published script is a portfolio adaptation of the original
academic workflow. The adapted version has been syntax-checked
but has not undergone a complete end-to-end rerun.


### Python Scripts and Implementation

The following scripts demonstrate selected components of the
residential suitability analysis, including weighted scoring,
raster statistics extraction and automated validation.

| Script | Functionality |
|---|---|
| [scoring.py](scripts/scoring.py) | Weighted multi-criteria scoring and suitability classification |
| [areas.py](scripts/areas.py) | Calculation of suitability class areas in hectares |
| [class_areas.py](scripts/class_areas.py) | ArcPy-based raster statistics extraction |
| [counts.csv](scripts/counts.csv) | Classified raster cell counts |
| [test_scoring.py](scripts/test_scoring.py) | Automated suitability scoring tests |
| [test_areas.py](scripts/test_areas.py) | Automated area calculation tests |

### Code Documentation

[View Python scripts and execution instructions](scripts/README.md)

The standalone Python examples can be executed without ArcGIS Pro.
The ArcPy raster extraction script requires an ArcGIS Pro Python environment.

### Programming techniques

- Reusable functions
- Dictionaries and loops
- Conditional statements
- File and directory management
- Raster map algebra
- Input validation
- Exception handling
- Progress reporting
- Automated output verification

### Python and ArcPy Modules

| Module | Application |
|---|---|
| arcpy.management | Spatial data management |
| arcpy.analysis | Vector geoprocessing |
| arcpy.conversion | Data format conversion |
| arcpy.sa | Spatial Analyst operations |
| os | File and directory management |

### Validation and Error Handling

The script incorporated checks for missing input datasets and invalid processing outputs.

Output verification included feature counts, coordinate reference systems, raster properties and suitability class statistics.

---

### Python Raster Output Verification

The final classified suitability raster generated through ArcPy was
evaluated using raster cell counts and area calculations.

Each 10 m × 10 m raster cell represents 100 m² (0.01 hectares).

| Suitability Class | Cell Count | Area (ha) |
|---|---:|---:|
| Very Low | 677 | 6.77 |
| Low | 64,545 | 645.45 |
| Moderate | 379,824 | 3,798.24 |
| High | 270,354 | 2,703.54 |
| Very High | 18,388 | 183.88 |
| **Total Classified Area** | **733,788** | **7,337.88** |

All five suitability classes were represented in the final Python
output. Areas containing NoData were excluded from the calculations.

---

## 9. Processing Performance

| Processing Method | Estimated Execution Time | Time Reduction |
|---|---:|---:|
| Manual ArcGIS Pro | 360 minutes | Baseline |
| ArcGIS ModelBuilder | 10 minutes | 97.22% |
| Python and ArcPy | 3 minutes | 99.17% |

The processing times illustrate the efficiency gains achievable through geospatial automation for this project.

### Methodological Considerations

The ModelBuilder workflow incorporated an additional precautionary 2 km flood setback, while the Python implementation retained the mapped flood extents without this additional setback.

Both workflows used a separate 2 km search buffer for proximity calculations.

The ModelBuilder and Python workflows produced different classified
areas of 7,032.51 ha and 7,337.88 ha respectively. Differences in
flood constraint implementation may have contributed to this
variation. The individual effect of this methodological difference
was not independently quantified. Processing time comparisons are indicative rather than controlled benchmarks of identical workflows.

---

## 10. Sensitivity Analysis

An alternative weighting scenario was developed to investigate the influence of increased transport accessibility weighting on residential suitability.

The road weighting increased from 15% to 20%, while the bus stop weighting increased from 10% to 15%.

The weights for commercial services and watercourses were reduced to compensate.

### Alternative Weighting Scenario

![Alternative Residential Suitability Map](maps/alternative.png)

*Figure 2. Residential suitability under alternative factor weights, prioritising road and public transport accessibility.*

| Suitability Category | Baseline (ha) | Alternative (ha) | Change (ha) |
|---|---:|---:|---:|
| Very Low to Moderate | 4,039.09 | 4,187.12 | +148.03 |
| High | 2,833.24 | 2,635.82 | -197.42 |
| Very High | 160.18 | 209.57 | +49.39 |
| **Total classified area** | **7,032.51** | **7,032.51** | **0.00** |

Approximately **11.26% of previously classified raster cells changed suitability class** following the adjustment of factor weights.

The results demonstrate how changes in planning priorities can influence spatial suitability rankings.

---

## 11. Comparison with Residential Zoning

Eight A2 New Residential polygons were extracted from GeoHive GZT Current Plan zoning data and compared with the baseline suitability model.

The zoning dataset was independent of the suitability scoring process.

### Residential Zoning Comparison Map

![GeoHive Residential Zoning Comparison](maps/zoning.png)

*Figure 3. Spatial comparison between modelled residential suitability and eight A2 New Residential zoning polygons extracted from GeoHive GZT Current Plan data.*

| Classification within A2 zoning | Area (ha) |
|---|---:|
| High suitability | 23.30 |
| Very High suitability | 14.43 |
| Unclassified | 18.56 |
| **Total zoned area** | **56.29** |

Approximately **67% of the officially zoned residential area** coincided with land classified as High or Very High suitability.

The remaining 33% was unclassified due to exclusions or unavailable input values.

This comparison provides an indication of spatial correspondence between the model outputs and existing planning designations. It does not establish predictive accuracy or development permission.

---

## 12. Limitations and Future Development

### Limitations

- Euclidean distance does not represent actual travel distance or journey time.
- Existing residential properties provide an indirect indication of potential utility access.
- Dataset resolution and metadata limitations introduce uncertainty.
- Factor weights reflect the selected analytical assumptions.
- Classified land requires further site-specific investigation.

### Proposed Improvements

- Network-based accessibility analysis using ArcGIS Network Analyst.
- Walking-time service areas for schools and public transport.
- Spatial ETL automation using FME.
- Spatial database integration using PostgreSQL and PostGIS.
- Interactive web mapping and layer exploration using ArcGIS Online.
- Integration of existing suitability maps and 3D visualisations into ArcGIS StoryMaps.
- Flood-related transport accessibility assessment.

---

## 13. Author

**Victor Oluwatimileyin Kola-Lawal**

MSc Geospatial Engineering and Data Management  
Technological University Dublin, Ireland

---

## Acknowledgements

This project was undertaken as part of postgraduate coursework at Technological University Dublin.

The original programming workflow incorporated adapted university laboratory materials. AI-assisted development supported selected debugging, validation and structural organisation tasks. 

The underlying geographical datasets remain subject to their respective ownership and licensing conditions. Original restricted datasets are not redistributed through this repository.
