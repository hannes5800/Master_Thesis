# 3 Methodology

This chapter describes the data and methods used to build and evaluate the fossil potential modeling workflow. The workflow combines public fossil occurrence and geological data in a grid-based spatial machine learning approach. The chapter first defines the study area and spatial framework, followed by the data sources and dataset construction. The later sections describe the modeling approach, validation design, evaluation metrics, and final mapping workflow.

The implementation was organized into reproducible workflow steps. The first notebook, 01_dataset_construction_and_eda.ipynb, covers the PBDB audit, grid-based target-label construction, Macrostrat parsing, initial feature construction, exploratory checks, and construction of the initial modeling dataset. The later notebooks cover modeling, validation, and mapping and are described in the corresponding sections of this chapter.

## 3.1 Study area and spatial grid

The thesis uses a grid-based spatial modeling design. The study area is divided into regular grid cells, with each cell representing one observation in the modeling dataset. Fossil occurrence records from PBDB are assigned to these cells, while Macrostrat-derived geological information is linked to them through centroid queries. This creates a common structure for combining paleontological and geological data.

This design is a practical simplification. Fossil occurrences are point or locality-based records, while geological information varies spatially and may include several mapped units within one grid cell. A grid-based approach cannot represent every local geological or taphonomic detail, but it provides a consistent spatial structure for data integration, analysis, modeling, validation, and mapping. Grid-based approaches have also been used in previous fossil locality modeling studies, but the spatial resolution depends on the study design and scale (Wills et al. 2018: 188, 193).

### 3.1.1 Study area

The spatial scope of the thesis is the Western United States. This study area is represented by the bounding box [-125, -102, 33, 49], corresponding to longitude limits from -125° to -102° and latitude limits from 33° to 49°. The same bounding box was used for the PBDB occurrence query, grid construction, and Macrostrat centroid queries. 

The Western United States was selected because it contains important dinosaur-bearing regions while remaining manageable for a reproducible master’s thesis workflow. The study area includes parts of the Western Interior Basin and formations such as the Cedar Mountain Formation in Utah (Burk 2023: 4-5; Dean et al. 2025: 1973-1974). Compared with a continental or global study area, the selected region also limits the number of grid cells and geological queries required by the workflow.

The study area is not intended to represent all dinosaur-bearing regions of North America. Instead, it defines the spatial extent in which the workflow is developed and evaluated. Predictions outside the bounding box are not part of the thesis, and the results only apply to this area.

### 3.1.2 Grid design

The entire grid is made up of regular 0.1° × 0.1° longitude-latitude grid cells. The grid was constructed in geographic coordinates using the coordinate reference system EPSG:4326. With the selected bounding box and resolution, it contains 230 columns, 160 rows, and 36,800 cells. Each cell has a unique `cell_id`, and the grid is ordered from south to north by rows and from west to east by columns. 

The grid was created specifically for this thesis and saved as `grid_cells.parquet` in the interim data directory `data/interim`. The same grid is used throughout the workflow. PBDB occurrences are assigned to grid cells, Macrostrat is queried at cell centroids, target labels are defined at grid-cell level, and the initial modeling dataset contains one row per cell.

The 0.1° resolution was chosen as a compromise between spatial detail and computational feasibility. A finer grid would increase the number of cells and Macrostrat queries. It could also make the modeling workflow more sensitive to coordinate uncertainty in the fossil occurrence records. A coarser grid would reduce computational cost but would also combine more spatial and geological variation into each cell. The chosen grid resolution is therefore a useful intermediate scale.

Because the grid is defined in geographic coordinates, all cells have the same angular dimensions but not the same physical area. The physical width of a longitude degree decreases with latitude as meridians converge toward the poles. As a result, all cells within one grid row have the same physical area, while cell area decreases toward the north. This limitation is considered when interpreting the results later in this thesis. 

The grid boundary rule was defined so that the study-area boundary is included. Points on internal boundaries are consistently assigned to the cell to the east or north, while points on the maximum longitude or latitude boundary are assigned to the final column or row. This avoids unclear assignments for occurrences located exactly on grid boundaries.

The grid forms the basis of the later presence-background dataset. A cell is labeled as positive if it contains at least one retained target PBDB occurrence after the audit and grid assignment described in Sections 3.3.1 and 3.3.2. Cells without retained target records are background-candidate cells, not confirmed absences.