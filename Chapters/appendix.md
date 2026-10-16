# Appendix

This appendix explains how to reproduce the computational workflow. It covers both reproducing the thesis results using the saved raw data and rerunning the workflow with newly downloaded raw data.

## Reproducibility description

The analysis was implemented as a reproducible workflow based on scripts and notebooks. The PBDB occurrence snapshot and Macrostrat grid-cell response snapshot used for the thesis results were retrieved on 8 July 2026. The Macrostrat lithology-definition snapshot used to resolve standardized lithology identifiers was saved separately on 6 September 2026. Because these public data sources can change over time, exact reproduction of the reported results should use the saved raw snapshots, metadata, intermediate files, and model outputs stored in the project repository.

The workflow uses helper modules in the `src` folder. These modules support data processing, feature construction, checks, candidate selection, and output handling. The main analytical workflow is implemented in the three notebooks. Intermediate data, model outputs, report tables, figures, and metadata are saved in the project directory according to the repository structure.

The computational workflow was implemented in Python. The Python packages used by the scripts and notebooks are documented in the `requirements.txt` file in the project repository. The environment should be prepared from this file before executing either the saved-data reproduction workflow described below or a fresh-data rerun.

### Reproducing the thesis results from saved data

To reproduce the thesis results, the data-acquisition scripts should not be rerun. Exact reproduction relies on the saved source snapshots and acquisition metadata stored in the repository. The notebooks should be executed from the project root directory in the following order:

1. `01_dataset_construction_and_eda.ipynb`
2. `02_modeling_and_validation.ipynb`
3. `03_mapping_and_interpretation.ipynb`

The first notebook audits the PBDB occurrence data, constructs the grid-level target labels, parses the saved Macrostrat responses, constructs the geological predictor candidates, performs the initial exploratory analysis, and saves the initial modeling dataset.

The second notebook defines the eligible modeling sample, final predictor set, preprocessing workflow, spatial validation design, model comparison and selection, held-out test evaluation, and held-out permutation-importance analysis.

The third notebook uses the fixed selected workflow to create the final fossil potential surface, the out-of-sample comparison surface, the stability comparison, and the high-potential background-candidate outputs.

### Running the workflow with newly downloaded data

The workflow can also be rerun with newly fetched PBDB and Macrostrat data. In this case, the raw-data acquisition steps must be repeated before the three notebooks are executed. Existing thesis snapshots should be preserved if they are still required for exact reproduction, and overwrite options should only be used when intentionally replacing existing acquisition files.

The general execution order is:

1. Run `scripts/query_pbdb.py`, which retrieves the PBDB occurrence data using the thesis query parameters.
2. Run `scripts/build_grid.py`, which creates the thesis analysis grid.
3. Run `scripts/query_macrostrat.py`, which queries Macrostrat for the thesis grid-cell centroids.
4. Run `scripts/query_macrostrat_lithology_definitions.py`, which retrieves the Macrostrat lithology definitions.
5. Run `01_dataset_construction_and_eda.ipynb`.
6. Run `02_modeling_and_validation.ipynb`.
7. Run `03_mapping_and_interpretation.ipynb`.

A fresh-data rerun follows the same methodological workflow but is not expected to reproduce the thesis numbers exactly. PBDB and Macrostrat are dynamic data sources, so new API responses may contain added, removed, or revised records. Differences in the source data can affect the PBDB audit, Macrostrat features, eligible modeling sample, model comparison, selected outputs, and final map.

For exact reproduction of the thesis results, the saved PBDB occurrence and Macrostrat grid-cell response snapshots from 8 July 2026 should therefore be used together with the separately saved Macrostrat lithology-definition snapshot and its retrieval metadata.