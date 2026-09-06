## 3.3 Dataset construction

This section describes how the PBDB and Macrostrat source data were transformed into the initial grid-level modeling dataset in Notebook 01. The process includes the PBDB audit and target-label construction, Macrostrat parsing and geological feature construction, and the combination of both data sources into one table with one row per grid cell.

The output of this step is not the final training dataset. The background strategy, final predictor set, preprocessing, and validation design are defined later in Notebook 02. More detailed Macrostrat descriptors are retained in a separate intermediate table.

### 3.3.1 PBDB target definition and audits

The raw PBDB snapshot contained 5,053 occurrence records. Initial checks confirmed that all records had unique PBDB occurrence identifiers, that the coordinates were valid numeric values, and that all records were located within the study-area bounding box. No duplicate occurrence identifiers or records outside the study area were found.

Although the PBDB query was designed to target Mesozoic non-avian dinosaurs, the returned records required further review before target-label construction. Three audit steps were considered: avian-related records, ichnotaxa or form taxa, and records with taxonomic uncertainty or broad taxonomic resolution.

The first audit checked for avian-related records because the taxonomic scope of this thesis is non-avian dinosaurs. A predefined list of avian or Mesozoic bird-related terms was used, which includes `Aves`, `Avialae`, `Ornithurae`, `Ornithuromorpha`, `Enantiornithes`, `Avisauridae`, `Hesperornithiformes`, `Hesperornithes`, `Hesperornithidae`, `Ichthyornithes`, and `Brodavidae` (Wu et al. 2025: 1-2; O’Connor 2022: R1166-R1168; Bell and Chiappe 2022: 1-2, 10; Clarke 2004: 5-7; Atterholt et al. 2018: 1-2, 5; Martin et al. 2012: 59-60). This list is based on a broad literature review as a practical screening step and is not intended to be a complete list of Mesozoic birds. 

These terms were searched in the identified name, accepted name, primary name, class, order, family, and genus fields. Matching was based on complete taxonomic terms rather than substrings. This prevented terms such as `Aves` from matching unrelated longer names. The audit identified 21 avian-related records, which were marked for exclusion from the primary target set.

The second audit step identified ichnotaxa and form taxa. Ichnotaxa are taxonomic names applied to trace fossils, such as tracks or other biological traces. Form taxa are based on particular forms, parts, life-history stages, or preservational states. PBDB identifies these categories through the structured `flags` field, where `I` indicates an ichnotaxon, `F` a form taxon, and `IF` a combination of both (Uhen et al. 2026: 30-31). Records containing `I` and/or `F` were marked for exclusion from the primary target set. This affected 472 records.

The third audit step documented taxonomic uncertainty and broad taxonomic resolution. Records were flagged when they contained uncertainty markers such as `cf.`, `aff.`, or `?`, `informal` or `indet.` markers, or accepted classifications broader than genus level (Uhen et al. 2026: 9, 42). These flags were retained for documentation but were not used as automatic exclusion criteria. Broad or uncertain records can still provide evidence of a recorded non-avian dinosaur occurrence, especially when the accepted classification remains inside the target group. Excluding all such records would have removed many records only because their taxonomic resolution was broad or uncertain. However, records were still excluded if one of the other two exclusion criteria applied.

The final retention rule excluded records that were either avian-related or marked by PBDB as ichnotaxa or form taxa. All other records were retained, including records with documented taxonomic uncertainty or broad resolution. This led to 4,560 retained target records and 493 excluded records. The excluded records consisted of 21 avian-related records and 472 ichnotaxon or form-taxon records, with no overlap between the two exclusion categories.

The audited table was saved as `data/interim/pbdb_target_occurrences_audited.parquet`. It documents the original PBDB information together with the audit flags, matched avian terms, retention decision, and audit reason, so both retained and excluded records remain traceable.

### 3.3.2 Grid-based target-label construction

After the PBDB audit, the 4,560 retained target records were assigned to the thesis grid using their longitude and latitude coordinates and the boundary rule defined in Section 3.1.2. All retained records were successfully assigned to grid cells, so no records were lost during this step. The occurrence-level records were then aggregated to grid-cell level.

A cell received `target_label = 1` if it contained at least one retained PBDB target occurrence and `target_label = 0` otherwise. This produced 783 positive cells and 36,017 background-candidate cells. A zero label means that no retained target occurrence from the PBDB snapshot was assigned to this cell. It does not indicate a confirmed absence.

The grid-level table also stores `has_target_record` and `n_target_occurrences` for checks and reporting. Because both fields are derived directly from the target occurrences, they are not used as predictors. This prevents target leakage in the later modeling workflow. The grid-level target-label table was saved as `data/interim/grid_target_labels.parquet`.

### 3.3.3 Macrostrat feature construction

Notebook 01 loaded the saved Macrostrat JSONL responses, retained the latest response for each grid cell, and parsed the returned geologic-unit information. All 36,800 grid cells were represented. Macrostrat returned at least one unit for 33,536 cells and no unit for 3,264 cells. A no-record response means that the API returned no mapped geologic unit for the queried centroid. These cells remained part of the complete study grid.

The parsed unit-level table contained 33,545 records for the 33,536 cells with Macrostrat data. Most centroids returned one unit, while nine returned two. The complete parsed table was saved as `data/interim/macrostrat_units_parsed.parquet`, so the complete unit-level information remains available.

To create one geological feature row per grid cell, the first returned geologic map unit at each centroid was selected as a single-unit representation. This is a simplification because it does not represent all geological variation within a grid cell or all units returned at a centroid. Only nine centroids returned more than one unit, and each of these returned two. The number of returned units was retained as `n_macrostrat_units`, while the complete unit-level information is available in the parsed table.

Several geological predictor candidates were constructed from the first returned unit. `has_macrostrat_record` indicates whether a grid cell returned at least one Macrostrat record. The younger and older age bounds of the selected unit were retained as `macrostrat_t_age` and `macrostrat_b_age`. The standardized time interval associated with the unit was retained as `macrostrat_best_int_name`.

Boolean age-overlap features were created for the Mesozoic and its periods Cretaceous, Jurassic, and Triassic. These features indicate whether the geological unit overlaps any of the time intervals. The boundary values follow the International Chronostratigraphic Chart v2026/06. The Mesozoic is defined as 66.0 to 251.902 Ma, the Cretaceous as 66.0 to 143.1 Ma, the Jurassic as 143.1 to 201.4 Ma, and the Triassic as 201.4 to 251.902 Ma (International Commission on Stratigraphy 2026). The overlap check used a strict rule because a unit had to overlap an interval rather than only touch its boundary. For example, a unit that only touched the Mesozoic boundary at 66 Ma was not classified as overlapping the Mesozoic.

Lithology features were constructed from the standardized identifiers in the selected unit's macrostrat_liths field. The identifiers were resolved through a separately saved snapshot of the Macrostrat lithology definitions, which provide name, group, type, and broad class information. The data contained 96 lithology IDs and names, 13 types, eight non-empty groups, and three classes.

Name-level indicators were not retained because the name frequencies had a long-tail distribution. This means common names such as sandstone and shale occurred in many grid cells, whereas several specific names occurred in only one or a few cells. The group level was also not retained because it contained missing values and combined different classification concepts. 

The selected lithology representation therefore consists of three binary class indicators for sedimentary, igneous, and metamorphic lithologies. These provide broad lithological context. Thirteen binary type indicators were retained as well for more geological detail. All observed types occurred in at least 201 Macrostrat-covered cells. For each class and type, a binary indicator was set to `True` if at least one lithology identifier of the selected unit belonged to that category. The indicators are not mutually exclusive because one unit can contain several lithology identifiers. The numeric feature `n_lith_ids` records the number of unique standardized lithology identifiers attached to the selected unit. It is not interpreted as the complete lithological diversity of the grid cell.

The source-derived fields `macrostrat_unit_name`, `macrostrat_strat_name`, `macrostrat_lith`, and `macrostrat_liths` were retained in the intermediate Macrostrat table but excluded from the processed modeling dataset. The unit and stratigraphic names are high-cardinality descriptors, while the raw lithology fields would require additional encoding and partly duplicate the selected lithology features.

Cells without Macrostrat records were retained in the grid-level feature table. For these cells, `has_macrostrat_record` was set to `False`, the count features were set to zero, and the derived binary indicators were set to `False`. The source-derived descriptors, age bounds, and interval name remained missing. For these cells, the `False` indicators mean that no Macrostrat information was available.

The complete Macrostrat feature table was saved as `data/interim/macrostrat_grid_features.parquet`. A reduced in-memory table contains only the Macrostrat columns selected for modeling dataset construction. This reduced version was then combined with the PBDB target-label table to construct the initial modeling dataset.

### 3.3.4 Initial modeling dataset

The final construction step in Notebook 01 merged the grid-level PBDB target-label table with the selected Macrostrat features by `cell_id`. Both tables contained one row per grid cell, and no additional Macrostrat feature selection was performed during the merge.

The resulting dataset was saved as `data/processed/modeling_dataset_initial.parquet`. It contains 36,800 rows and 38 columns, retaining the complete study grid. The 38 dataset columns include one identifier, eight grid metadata fields, the response and target-derived fields, four geological numeric candidates, 21 geological binary candidates, and one geological categorical candidate. A compact overview of all features in the initial modeling dataset is provided in Table 1. The complete column-level dictionary, including definitions and documentation references, is also recorded in Notebook 01. Out of all cells, 783 have a positive target label, indicating at least one recorded non-avian dinosaur fossil occurrence. 36,017 cells are background-candidate cells with no recorded target fossil occurrence. Finally, 33,536 cells have a Macrostrat record and 3,264 do not.

<Table 1: table_01_initial_modeling_dataset_structure>

The initial modeling dataset is not yet the final training dataset. The final predictor matrix, treatment of missing geological values, background strategy, preprocessing, and spatial validation design are defined in Notebook 02. This keeps dataset construction separate from the later modeling and validation decisions.