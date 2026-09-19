## 3.2 Data sources

This thesis uses two main public data sources. The Paleobiology Database (PBDB) was queried for fossil occurrence records, and Macrostrat was queried for geological information at the grid-cell centroids. PBDB provides the records used to construct the target labels, while Macrostrat provides geological data used to construct geological predictor candidates. Both sources were accessed through public APIs, and the downloaded source data and query metadata were saved before later processing.

Using public data sources supports reproducibility. However, both databases are updated over time, so their current contents may differ from the data used in this thesis. This thesis is based on a specific data snapshot, and the corresponding query parameters, request URLs, retrieval dates, and source files were saved as part of the workflow. The PBDB and Macrostrat data used in this thesis were retrieved on 8 July 2026. The Macrostrat lithology definitions used to resolve standardized lithology identifiers were saved separately together with their metadata.

### 3.2.1 Paleobiology Database

The Paleobiology Database is an online public resource for paleontological data. It provides fossil occurrence records together with taxonomic, geographic, geological, collection, and bibliographic information. The database is maintained by a broad international paleontological research community (Uhen et al. 2026: 1-2).

PBDB is used in this thesis as the source of recorded fossil occurrences for target-label construction. It is not used as evidence of true fossil absence. Cells without retained target records are later treated as background-candidate cells, as described in Section 3.3.2.

The PBDB data were downloaded through the PBDB occurrence-list API endpoint. The API uses URL-based requests with parameters that define the requested taxonomy, time interval, geographic extent, and output fields, and it can return machine-readable data such as JSON (Peters and McClennen 2016: 4-5). For this thesis, the version 1.2 endpoint `occs/list.json` was used, which returns information about one or more occurrences (PBDB n.d.-a; PBDB n.d.-b).

The raw PBDB query was designed to target Mesozoic non-avian dinosaur records in the Western United States. The query used `base_name=Dinosauria^Aves`, the named interval `Mesozoic`, `timerule=major`, the study area bounding box, and `cc=US`. Additional output fields were requested for coordinates, taxonomy, identification, locality, time, stratigraphy, lithology, environment, references, and collection information. The exact query parameters are stored in the implementation metadata.

The PBDB User Guide recommends reporting the date and parameters of a PBDB download because the database is updated over time (Uhen et al. 2026: 4). The downloaded occurrence records were therefore saved together with the query metadata in a JSON snapshot, which serves as the reference source file for the workflow. A Parquet copy of the occurrence table was also saved for convenient analysis.

Although the query was designed to target non-avian dinosaurs, the returned data still required further checks before target-label construction. PBDB occurrences can contain uncertain identifications and taxonomic information that may change as taxonomic opinions are updated (Uhen et al. 2026: 3, 9, 42). Trace fossils and form taxa also required checking against the intended target definition of non-avian dinosaurs. The records were therefore audited before target-label construction, as described in Section 3.3.1.

### 3.2.2 Macrostrat

Macrostrat is a geological data platform that combines information about rock units, geological ages, lithology, stratigraphic names, and geological maps. It links geological information to spatial and temporal data and provides access through a public API (Peters et al. 2018: 1393, 1395-1396, 1404).

Macrostrat was used because it provides standardized geological information that can be transformed into grid-level predictor candidates. Macrostrat does not provide fossil potential variables. Instead, the geological attributes are processed to build dataset features which are then used in the workflow.

The central Macrostrat element used in this thesis is the geological unit. Macrostrat units represent rock or sediment bodies that are distinguished by genetic, lithological, chronological, or stratigraphic properties. Units can include information such as lithology, age estimates, stratigraphic names, and spatial context (Peters et al. 2018: 1395). These properties make Macrostrat useful for deriving broad geological features such as whether a grid-cell centroid intersects a unit with Mesozoic age overlap or sedimentary lithology.

The Macrostrat API was queried at the centroid of each grid cell. The endpoint was `https://macrostrat.org/api/v2/geologic_units/map`, using `scale=medium` and `format=json`. This query returns geological map-unit information for a latitude-longitude coordinate (Peters et al. 2018: 1404).

The raw query results were stored in a JSONL file before parsing and feature construction. All 36,800 grid-cell centroids were queried. Macrostrat returned geological records for 33,536 cells, while 3,264 cells returned no records. Cells without returned records remained part of the complete grid and were handled later when the eligible modeling sample was defined.

Macrostrat provides standardized geological information from existing maps and other source data rather than field observations collected specifically for each grid cell (Peters et al. 2018: 1394, 1400). It is therefore used in this thesis as a reproducible source of broad geological context rather than as a complete representation of local geology.

The transformation of the returned Macrostrat information into age- and lithology-based predictor candidates is described in Section 3.3.3.