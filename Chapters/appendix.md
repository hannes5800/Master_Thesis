# Appendix

## Reproducibility description

The analysis was implemented as a reproducible workflow based on scripts and notebooks. The thesis results are tied to the saved PBDB and Macrostrat data snapshots retrieved by the scripts on 8 July 2026. Because both databases can change over time, exact reproduction of the reported results should use the saved raw responses, metadata, intermediate files, and model outputs stored in the project repository.

The workflow uses helper modules in the `src` folder. These files support feature construction, checks, candidate selection, and output handling, but the main execution order is defined by the three notebooks. Intermediate data, model outputs, report tables, figures, and metadata are saved in the project directory according to the repository structure.

The computational workflow was implemented in Python. The Python packages used by the scripts and notebooks are documented in the accompanying `requirements.txt` file in the project repository. The environment should be prepared from this file before executing either the saved-data reproduction workflow as described in A.1, or a fresh-data rerun as described in A.2. Individual package documentation is only listed in the references where it is explicitly cited in the thesis text, captions, or appendix.

### Reproducing the thesis results from saved data

To reproduce the thesis results, the data-acquisition scripts should not be executed, because they would gather new raw data. Instead, the workflow should be run from the project root directory using the saved data snapshots and metadata. The notebooks should be executed in the following order:

1. `01_dataset_construction_and_eda.ipynb`
2. `02_modeling_and_validation.ipynb`
3. `03_mapping_and_interpretation.ipynb`

The first notebook constructs the initial grid-level modeling dataset. It covers the PBDB audit, grid-based target-label construction, Macrostrat response parsing, geological feature construction, exploratory checks, and the initial modeling dataset. The second notebook defines the eligible modeling sample, final predictor set, preprocessing workflow, spatial validation design, model comparison, model selection, held-out test evaluation, and held-out permutation-importance analysis. The third notebook uses the fixed selected workflow to create the final production surface, diagnostic comparison surface, and robust high-potential background-candidate outputs.

### Running the workflow with newly downloaded data

The workflow can also be rerun with newly downloaded PBDB and Macrostrat data. In this case, the raw data acquisition steps must be repeated before the three notebooks are executed. The general order is:

1. Run `query_pbdb.py`, which is the PBDB data acquisition step with the thesis query parameters.
2. Run `build_grid.py`, which creates the thesis analysis grid.
3. Run `query_macrostrat.py`, which is the Macrostrat data acquisition step for the thesis grid-cell centroids.
4. Run `01_dataset_construction_and_eda.ipynb`.
5. Run `02_modeling_and_validation.ipynb`.
6. Run `03_mapping_and_interpretation.ipynb`.

A fresh-data rerun follows the same methodological workflow, but it is not expected to reproduce the thesis numbers exactly. PBDB and Macrostrat are dynamic data sources, so new API responses may contain added, removed, or revised records. Differences in raw input data can change the PBDB audit results, Macrostrat feature table, modeling sample, model comparison, selected outputs, and final map. For exact reproduction of the thesis results, the saved snapshots from 8 July 2026 should therefore be used.