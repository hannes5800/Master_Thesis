# Checks to be done 
- Updating Chapter 1 thesis structure section after compelting Chapter 4
- Renaming Figures so they include numbers for the thesis text
- Are research questions from chapter 1 answered? -> if not, reframing them?
- Adding last execution to each Notebook
- Typos and spelling error []
- Capitalizing major nouns + headers
- Notebook 02: interpretation for plots
- Notebooks 02 + 03: Plot fonts same font as thesis (Arial)
- "gap_from_xxx" -> make it intuitiv if it is negative or positiv
- Highlighting that Fold 3 reports high values
- Notebook 02, 8.2: Not all possible combinations were tested -> explain why!
- Notebook 02: Checkpoint directories + directories in general are not defined in the beginning -> change that?
- Renaming variables?
- Check whether certain functions/functionalities can be modularized (outsourced to the modules)
- Adding comments to code
- Check files in src for coding "style" -> too structured at the moment
- Multiple citations in alphabetical order []
- Doubled citaion, e.g. (Kaur et al. 2024: x) after paragraph was already introduced with Kaur (2024) []
- Simple but academic wording []
- Notebook 02: "svg" set in the beginning []
- Notebook 02: apply set_aspect to figures []
- Notebook 03: "svg" set in the beginning []

- Chapter 3.1: cite a GIS/cartography source for geographic-coordinate grids not being equal-area []
- Chapter 3.2.1: foot note for PBDB URL used (maybe also for MAcrostrat in 3.2.2)

# Backup Text

PROJECT CONTINUATION CONTEXT — STATE AFTER FINALIZING NOTEBOOK 02

Please treat this message and the files uploaded immediately afterward as the authoritative continuation state of the thesis project. The existing material in this chat currently represents the state before Notebook 02 was started: revised Notebook 01, its relevant outputs and decisions, the literature inventory, and thesis chapters completed through Section 3.3.

The finalized Notebook 02 now supersedes older planning entries that still describe modeling decisions as open or Notebook 02 as a future task.

1. Thesis and workflow status

Thesis title:
“A Spatial Machine Learning Approach to Dinosaur Fossil Potential Mapping in the Western United States”

The project remains a Data Science / spatial machine learning thesis. Paleontology and geology are the application context.

Repository structure:

scripts/
src/
notebooks/
data/
experiments/
reports/

Notebook status:

- `01_dataset_construction_and_eda.ipynb`: finalized
- `02_modeling_and_validation.ipynb`: finalized
- Notebook 03: not started
- Thesis text: current through Section 3.3 in this chat

The agreed sequence is to complete Notebook 03 before drafting the remaining substantial methodology and results chapters. Before Chapters 4–6 are written, the complete thesis through Chapter 3 may be uploaded again as a consolidated reference.

2. Final Notebook 01 state

Notebook 01 constructs and audits the PBDB target records, grid labels, Macrostrat features, and initial modeling dataset.

Implemented study area:

- Western United States
- bounding box `[-125, -102, 33, 49]`
- deterministic 0.1° grid
- 36,800 grid cells

The finalized initial modeling dataset has:

- 36,800 rows
- 38 columns
- 783 positive cells
- 36,017 background-candidate cells
- 33,536 cells with Macrostrat records
- 3,264 cells without Macrostrat records

The response is presence-background, not presence-absence. A background cell means that no retained target occurrence was recorded there; it is not a confirmed fossil absence.

Important Notebook 01 outputs include:

- `data/interim/macrostrat_units_parsed.parquet`
- `data/interim/macrostrat_grid_features.parquet`
- `data/processed/modeling_dataset_initial.parquet`
- the associated modeling-dataset metadata JSON

Use the finalized Notebook 01 files rather than older drafts if any column counts or feature descriptions conflict.

3. Final Notebook 02 purpose and structure

Notebook 02 is titled `02_modeling_and_validation.ipynb`. It is complete, executed from a restarted kernel, and audited.

Its final structure is:

1. Imports and project paths
2. Load and validate the initial modeling dataset
3. Define response, exclusions, metadata, and predictor groups
4. Inspect and retain predictor candidates
5. Define the modeling sample and final predictor set
6. Construct the spatial validation design
7. Define preprocessing, evaluation, and model configurations
8. Tune and compare models using development-region spatial validation
9. Evaluate and interpret the selected workflow on the held-out southern region
10. Save and verify modeling and evaluation outputs

Notebook 02 has sequential execution counts, no error outputs, and validated checkpoint loading.

4. Modeling sample and predictors

Modeling is restricted to cells with at least one Macrostrat record:

- complete eligible sample: 33,536 cells
- positive cells: 781
- background-candidate cells: 32,755

Spatial partition:

- development region: 28,636 cells, 650 positives
- held-out southern test region: 4,900 cells, 131 positives

The southern test region is one contiguous spatial region. Its geometry and response-count feasibility were checked before modeling. After the split was fixed, its predictor and response rows were excluded from preprocessing, fitting, tuning, model-family comparison, and configuration selection.

Final predictors:

- 27 original predictors
- 6 numeric
- 20 binary
- 1 categorical

Coordinates are included as predictors. Target-derived reporting columns, identifiers, and invalid metadata are excluded. The exact predictor list is stored in the finalized notebook and `selected_model_specification.json`.

Preprocessing is fitted inside each pipeline:

- numeric: median imputation and `RobustScaler`
- binary: passthrough
- categorical: missing label `__missing__`, then one-hot encoding
- unknown categories handled with `infrequent_if_exist`
- `min_frequency=10`
- dense transformed output

The final development-region fit produced 97 transformed model inputs from the 27 original predictors.

5. Spatial validation and evaluation

Development-region validation uses five fixed spatial folds. Spatial blocks are assigned wholly to one fold. The held-out southern region remains separate from all development folds.

Primary metric:

- Average Precision

Secondary metric:

- ROC-AUC

Accuracy is not used because of the strongly imbalanced response.

The no-skill reference is a `DummyClassifier(strategy="prior")`. Its Average Precision corresponds to the regional positive share, and its ROC-AUC is 0.5.

The model outputs are interpreted as relative fossil-potential rankings, not calibrated probabilities of occurrence.

Average Precision and ROC-AUC were chosen before candidate-model comparison. During final configuration selection, a pragmatic absolute tolerance of 0.001 Average Precision was applied. The strict winner and configurations within this tolerance form a practical-tie set. This is not a confidence interval, equivalence test, or preregistered statistical threshold.

6. Model searches and selected workflow

Candidate families:

- regularized logistic regression
- Random Forest
- histogram gradient boosting
- no-skill reference baseline

Formal search totals:

- 91 candidate configurations
- one reference baseline
- 92 configurations including the baseline
- 460 formal fold-level results

The formal results contain the documented initial search and targeted refinement only.

Strict Random Forest winner:

- `random_forest_17`
- unrestricted maximum depth
- mean AP: 0.121989

Selected practical-tie configuration:

- family: Random Forest
- configuration ID: `random_forest_06`
- `n_estimators=400`
- `criterion="gini"`
- `max_depth=24`
- `min_samples_leaf=5`
- `max_features="sqrt"`
- `class_weight="balanced_subsample"`
- fixed random seed

The AP difference from the strict winner is only 0.000424, below the stated tolerance. The depth-limited configuration was selected because it imposes a clear complexity restriction while retaining comparable AP, ROC-AUC, and fold variation.

Selected development spatial-CV performance:

- mean Average Precision: 0.121565
- AP standard deviation: 0.042440
- mean ROC-AUC: 0.849808
- ROC-AUC standard deviation: 0.030624

Temporary post-hoc exploratory experiments were conducted during development but are not part of the official search tables, saved rankings, or model selection. Only a short sensitivity note remains in the notebook. Do not reintroduce those temporary results or reopen the search unless there is a serious methodological error.

7. Held-out southern evaluation

A fresh selected pipeline was fitted on all 28,636 development cells and applied unchanged to the 4,900 held-out southern cells.

Held-out results:

- positive share / AP no-skill reference: 0.026735
- Average Precision: 0.198839
- approximately 7.44 times the AP reference
- ROC-AUC: 0.866610

The held-out AP is substantially above the development-fold mean but only slightly above the strongest individual development fold, whose AP is approximately 0.1957. The ROC-AUC also lies within the development-fold range. The complete notebook audit found no evidence of target leakage or an incorrect score calculation.

Section 9 includes:

- the official fold-versus-test comparison table
- regional Average Precision plot
- held-out precision–recall curve
- held-out ROC curve
- interpretation Markdown after each figure

No classification threshold is selected. The purpose is continuous ranking.

8. Held-out permutation importance

Permutation importance is calculated on the held-out southern region using:

- the complete development-fitted pipeline
- the 27 original predictor columns
- Average Precision as the scoring metric
- 20 repetitions
- fixed random seed

Permutation occurs before preprocessing. The unchanged fitted pipeline then applies imputation, scaling, categorical encoding, and the fitted Random Forest. The results therefore describe predictor contribution through the complete workflow.

Leading held-out importance results, expressed as mean decrease in Average Precision:

1. `centroid_lng`: 0.045426
2. `macrostrat_t_age`: 0.044829
3. `macrostrat_best_int_name`: 0.039209
4. `type_organic`: 0.024194
5. `centroid_lat`: 0.022512

The leading longitude and age effects are similar in magnitude. The categorical interval-name result represents the complete categorical predictor, not an individual one-hot category.

Interpretation must remain cautious:

- importance is predictive reliance in one held-out region
- it is not causal geological importance
- correlated predictors can substitute for one another
- near-zero or negative values do not prove geological irrelevance
- coordinate importance may represent geological gradients, sampling structure, data availability, or a mixture of these

The importance results are final interpretation only and did not alter any modeling decision.

The importance calculation has its own validated operational checkpoint so later notebook executions reload the summary instead of repeating the approximately four-minute calculation.

9. Final Notebook 02 output package

Notebook 02 writes 12 official outputs and performs nine successful reload-and-consistency checks.

The principal artifacts are:

- `data/processed/modeling_sample_final.parquet`
- `experiments/final/selected_model_specification.json`
- `experiments/final/selected_model_pipeline_blueprint.joblib`
- `experiments/final/selected_model_evaluation_pipeline.joblib`
- `experiments/final/formal_model_fold_results.parquet`
- `experiments/final/formal_model_configuration_ranking.parquet`
- `experiments/final/selected_model_cv_fold_results.parquet`
- `experiments/final/held_out_test_predictions.parquet`
- `experiments/final/held_out_test_metric_summary.parquet`
- `experiments/final/held_out_permutation_importance.parquet`
- `experiments/final/selected_model_spatial_evaluation_comparison.parquet`
- `experiments/final/notebook_02_output_manifest.json`

Use the manifest and finalized notebook as the authority for exact current paths if renamed directories differ from older planning messages.

Pipeline distinction:

- `selected_model_pipeline_blueprint.joblib` is unfitted. Notebook 03 will clone it for the production fit and cross-fitted diagnostic models.
- `selected_model_evaluation_pipeline.joblib` is fitted on the development region only. It preserves the exact workflow that generated the held-out scores and is an audit/reproducibility artifact, not the production-map model.

All nine handover checks pass, including:

- complete eligible sample and fold assignments
- formal result counts
- selected-model CV reproduction
- held-out score and metric reproduction
- permutation-importance agreement
- unfitted blueprint validation
- evaluation-pipeline score reproduction
- JSON and manifest consistency

10. Agreed Notebook 03 methodology

Notebook 03 has not yet been implemented. Its structure must be discussed before coding.

Its main purpose is final map production and spatial interpretation.

Primary production surface:

- load the unfitted frozen pipeline blueprint
- fit it on all 33,536 eligible modeling cells
- generate one class-1 fossil-potential score for every eligible cell
- join scores to the complete 36,800-cell study grid
- leave the 3,264 cells without Macrostrat support unscored / missing, never set them to zero

The production model scores cells used in its own all-data fit. This is acceptable for constructing the final fitted potential surface because independent evaluation was already completed before refitting. However:

- production scores are not independent predictions
- do not calculate or report all-data training AP, ROC-AUC, PR curves, or ROC curves as generalization evidence
- all predictive-performance claims remain based on Notebook 02

Secondary cross-fitted diagnostic surface:

- refit the frozen workflow separately for the five development folds
- score each development fold with a model that did not train on that fold
- combine those out-of-fold development scores with the saved held-out southern scores
- compare this diagnostic surface with the primary production surface

The diagnostic surface should be clearly labeled as secondary. Development folds were already involved in model selection, so the combined surface is not a new fully independent test. Useful comparisons may include rank correlation, overlap among high-scoring cells, and spatial differences, with attention to possible fold-boundary or score-scale effects.

Feature importance does not need to be recalculated for the all-data production model. The official importance result is the held-out analysis from Notebook 02.

11. Working style and conventions

Please continue using the established workflow:

- notebook-first and thesis-facing
- explain methodology in Markdown before code
- inspect outputs before writing dependent interpretations
- simple, readable, reproducible code
- reusable helpers belong in `src/`, not as notebook functions
- use “modeling,” not “modelling”
- no trailing comma after the final item in lists, dictionaries, imports, or function calls
- concise checks can remain on one line where readable
- use `$\Rightarrow$` for compact result interpretations
- internal indices may remain zero-based, but displayed configuration numbers should be human-readable
- do not overemphasize runtime as a quality criterion
- preserve the distinction between positive cells, background candidates, and true absences
- preserve the distinction between relative fossil-potential scores and calibrated probabilities

The user wants to understand the methodology deeply. Explanations should therefore remain defensible enough to support later thesis writing without making the notebooks unnecessarily long.

12. Immediate next step

Do not begin Notebook 03 code immediately.

First inspect the finalized Notebook 02 and uploaded handover files, update any stale decision-tracker entries, and agree on the scientific purpose, section structure, expected outputs, and interpretation boundaries of Notebook 03.

After Notebook 03 is complete, continue the remaining thesis methodology and results writing.