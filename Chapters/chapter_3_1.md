# 3 Methodology

This chapter describes the data and methods used to build and evaluate the fossil potential modeling workflow. The workflow combines public fossil occurrence and geological data in a grid-based spatial machine learning approach. The chapter first defines the study area and spatial framework, followed by the data sources and dataset construction. The later sections describe the modeling approach, validation design, evaluation metrics, and final mapping workflow.

The implementation was organized into reproducible workflow steps. The first notebook, 01_dataset_construction_and_eda.ipynb, covers the PBDB audit, grid-based target-label construction, Macrostrat parsing, initial feature construction, exploratory checks, and construction of the initial modeling dataset. The later notebooks cover modeling, validation, and mapping and are described in the corresponding sections of this chapter.

## 3.1 Study design and spatial framework

The thesis uses a grid-based spatial modeling design. The study area is divided into regular grid cells, with each cell representing one observation in the modeling dataset. Fossil occurrence records from PBDB and Macrostrat-derived geological information are then assigned to the same cells. This creates a common structure for combining paleontological and geological data.

This design is a practical simplification. Fossil occurrences are point or locality-based records, while geological information varies spatially and may include several mapped units within one grid cell. A grid-based approach cannot represent every local geological or taphonomic detail, but it provides a consistent spatial structure for data integration, analysis, modeling, validation, and mapping. Grid-based approaches have also been used in previous fossil locality modeling studies, but the spatial resolution depends on the study design and scale (Wills et al. 2018: 188, 193).

### 3.1.1 Study area

The spatial scope of the thesis is the Western United States. In the implementation, this region is represented by the bounding box [-125, -102, 33, 49], with longitude limits from -125° to -102° and latitude limits from 33° to 49°. The bounding box was used consistently for the PBDB occurrence query, grid construction, and Macrostrat centroid queries. 

The Western United States was selected because it contains important dinosaur-bearing regions while still being manageable for a reproducible master’s thesis workflow. The region includes several important dinosaur-bearing areas and geological contexts that are relevant for Mesozoic dinosaur fossil records, including parts of the Western Interior and formations such as the Cedar Mountain Formation in Utah (Burk 2023: 4-5; Dean et al. 2025: 1973-1974). At the same time, the region is smaller and computationally more manageable than a continental or global study area. This is important because the workflow requires raw PBDB data acquisition, full grid construction, Macrostrat queries for all grid cells, feature construction, spatial validation, and model comparison.

The study area is not intended to represent all dinosaur-bearing regions of North America. It is a defined spatial extent for developing and evaluating a reproducible modeling workflow. Results should therefore be interpreted within this spatial scope. Predictions outside the bounding box are not part of the thesis, and the final fossil-potential map should not be generalized beyond the implemented study area without additional testing.

### 3.1.2 Grid design

The unit of analysis is a regular 0.1° × 0.1° longitude-latitude grid cell. The grid was constructed in geographic coordinates using the coordinate reference system EPSG:4326. With the selected bounding box and resolution, the grid contains 230 columns, 160 rows, and 36,800 cells. Each cell has a unique `cell_id`, and the grid is ordered from south to north by rows and from west to east by columns. 

The grid was created specifically for this thesis and is reproducible. It is stored in the interim data directory because it is not an external raw data source, but a spatial structure created for the analysis. The same grid is used throughout the workflow. This means PBDB records are assigned to grid cells, Macrostrat is queried at grid-cell centroids, target labels are constructed at grid-cell level, and the initial modeling dataset contains one row per grid cell. 

The 0.1° resolution was chosen as a compromise between spatial detail and computational feasibility. A finer grid would create more cells, increase the number of Macrostrat queries, and potentially make the modeling workflow more sensitive to coordinate uncertainty in fossil occurrence records. A coarser grid would reduce computational cost but would also combine more spatial and geological variation into each observation. The chosen grid resolution therefore provides a practical intermediate scale for combining public fossil occurrence records and geological data.

Because the grid is defined in degrees, all cells have the same angular size but not exactly the same physical area. The physical width of longitude degrees changes with latitude because meridians converge toward the poles. This means that the grid is not equal-area. In this thesis, the degree-based grid is therefore used as a practical modeling framework, not as an equal-area sampling design. This limitation is considered when interpreting spatial patterns and model outputs.

The grid boundary rule was defined so that the study-area boundary is included. Points on internal grid boundaries are assigned consistently to the cell to the east or north, while points exactly on the maximum longitude or latitude boundary are assigned to the final column or final row. This rule makes the point-to-cell assignment reproducible and avoids ambiguous cell assignments for occurrence records located on grid boundaries. 

The grid cells form the basis for the later presence-background dataset. A cell can be labelled as positive if it contains at least one retained target PBDB occurrence after the audit procedure, which is described in Sections 3.3.1 and 3.3.2. Cells without retained target records are background-candidate cells, not confirmed absences. This distinction is central to the modeling design and is discussed further in Section 3.3.2.