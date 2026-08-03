- Typos and spelling error []
- Capitalizing major nouns + headers
- Notebook 02: interpretation for plots
- Notebooks 02 + 03: Plot fonts same font as thesis (Arial)
- "gap_from_xxx" -> make it intuitiv if it is negative or positiv
- Highlighting that Fold 3 reports high values
- Notebook 02, 8.2: Not all possible combinations were tested -> explain why!
- Notebook 02: Checkpoint directories + directories in general are not defined in the beginning -> change that?
- Renaming variables?
- Check whether certai functions/functionalities can be modularized (outsourced to the modules)
- Adding comments to code
- Check files in src for coding "style" -> too structured at the moment
- Multiple citations in alphabetical order []
- Doubled citaion, e.g. (Kaur et al. 2024: x) after paragraph was already introduced with Kaur (2024) []
- Simple but academic wording []
- Notebook 02: "svg" set in the beginning []

- Chapter 3.1: cite a GIS/cartography source for geographic-coordinate grids not being equal-area []
- Chapter 3.2.1: foot note for PBDB URL used (maybe also for MAcrostrat in 3.2.2)

# Notebook 02:
## Open decisions

### 1. Background Options

- Option 1: loose background: Use all 36,017 non-positive cells as background. -> Problem: many water-covered cells
- Option 2: controlled random background sample. Sample a fixed number of background cells from all non-positive cells. -> Problem: may include many water-covered cells
- Option 3: geologically constrained background. Sample or select background cells from geologically plausible cells, for example cells with Macrostrat records or Mesozoic/sedimentary indicators. -> Better, but just using cells with Mesozoic/sedimentary indicators could lead to bad model...?
- Option 4: compare one main background strategy with one sensitivity baseline
Use a main geologically constrained strategy, plus loose-background comparison if time allows.

Candidate pools:
- all background candidate cells -> Option 5
- background cells with Macrostrat records -> Option 1
- background cells with first-unit Mesozoic overlap -> Option 3 or 4
- background cells with sedimentary-lithology indicator -> Option 3 or 4
- background cells with Mesozoic overlap OR sedimentary-lithology indicator -> Option 2

### 2. Predictor Set

Exclude/potentially exclude:
- target_label, has_target_record, n_target_occurrences  -> exclude (response variable or derived version)
- cell_id -> identifier, not predictor
- row, col, centroid coordinates -> do not exclude, but be careful due to spatial bias
- macrostrat_lith etc. -> do not exclude but open decision how to deal with them due to descriptive/categorical type

### 3. Missing-Value Handling

Missing values for some positive cells:
- macrostrat_t_age (259)
- macrostrat_b_age (259)
- macrostrat_best_int_name (855)

Option 1: use only complete binary/numeric non-missing features
Option 2: include t_age and b_age with median imputation
Option 3: include t_age and b_age with missing indicators

Use sklearn pipelines.
For numeric age features, use median imputation and possibly missing indicators.
For binary features, pass through unchanged.

### 4. Spatial validation

Some form of spatial validation should be used -> **Must be explained**

Possible Designs:
1. Spatial block cross-validation
2. Grouped cross-validation by coarse spatial blocks
3. Holdout spatial test region plus spatial CV within development data

Potentially safe workflow:
- Create coarse spatial blocks from row/col indices.
- Use block IDs as groups.
- Use GroupKFold or similar grouped validation.
-> Potential Questions: How large should spatial blocks be?
-> Diagnosis:block size, number of blocks, number of positive blocks, minimum/median/maximum positives per block

### 5. Models and metrics

- Models:Logistic Regression, Random Forest, HistGradientBoostingClassifier or GradientBoostingClassifier
- Primary Metric: Average Precision
- Secondary Metric: ROC-AUC
- Potential Third Metric (if any): precision/recall among top-ranked cells or top-ranked area fraction


---
## Outputs 

data/processed/modeling_training_dataset.parquet
data/processed/modeling_training_dataset_metadata.json

data/processed/spatial_blocks.parquet

data/results/model_cv_results.parquet
data/results/model_cv_predictions.parquet
data/results/model_comparison_summary.parquet

models/...

Before final thesis assembly, perform a tables/figures pass.
Potential Chapter 3 visuals:
- dataset-construction workflow figure
- data-source/output table
- modelling-dataset column-role table
Potential Chapter 4 visuals:
- positive-cell spatial distribution
- spatial validation blocks
- model performance comparison
- feature importance
- final fossil-potential map