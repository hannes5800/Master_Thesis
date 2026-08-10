No major open aspects from my side. Your decisions are coherent:
## 3.4 Modeling sample, predictors, and preprocessing

The initial modeling dataset described in Section 3.3 still contains the complete study grid. Notebook 02 therefore first defines the part of this dataset that is used for model development and evaluation. This step is necessary because the later models combine spatial information with Macrostrat-derived geological predictors. Cells without Macrostrat support cannot be treated in the same way as cells with a returned geological unit.

### 3.4.1 Eligible modeling sample and background strategy

The eligible modeling sample was restricted to grid cells for which Macrostrat returned at least one mapped geological unit. This rule retained 33,536 cells and excluded 3,264 cells without Macrostrat records. The excluded cells were not interpreted as low-potential locations. They were excluded because the selected geological data source did not provide the minimum unit-level information required by the modeling workflow.

The eligible sample contained 781 positive cells and 32,755 background-candidate cells. Two positive cells from the complete grid had no Macrostrat record and were therefore outside the supported modeling area. These cells were not reclassified as background. They remained documented as positive cells without model support and later received no fossil-potential score.

The background class was defined according to the presence-background framing introduced earlier. A positive cell contains at least one retained PBDB target occurrence. A background-candidate cell contains no retained target occurrence in the PBDB snapshot used for this thesis. This does not mean that the cell is a confirmed fossil absence. It only means that no retained target record was assigned to that cell.

All eligible background-candidate cells were retained for modeling, so no random subset of background cells was drawn. This keeps the supported modeling area complete and avoids adding another sampling step to the workflow. The consequence is a strongly imbalanced modeling sample, because positive cells make up only about 2.3% of the eligible cells. This imbalance is handled later through suitable evaluation metrics and model configurations rather than by interpreting background cells as true absences.

### 3.4.2 Final predictor set

The final predictor set was derived from the candidate fields in the initial modeling dataset. Identifiers, target-derived reporting fields, and metadata-only grid fields were excluded from the predictor matrix. This prevents target leakage and avoids passing fields to the model that are only needed for validation, mapping, or reproducibility.

The field `has_macrostrat_record` was also removed from the final predictor set. It was important for defining the eligible modeling area, but after this restriction every remaining cell had a Macrostrat record. The variable therefore became constant within the modeling sample and could no longer distinguish between observations.

The final predictor set contained 27 predictors. Six predictors were numeric: centroid longitude, centroid latitude, the number of returned Macrostrat units, the number of standardized lithology identifiers, and the younger and older numerical age bounds of the selected Macrostrat unit. Twenty predictors were binary geological indicators, including Mesozoic interval-overlap indicators, lithology-class indicators, and lithology-type indicators. One predictor, `macrostrat_best_int_name`, was retained as a categorical geological predictor.

Including centroid longitude and latitude means that the model is allowed to learn spatial structure as well as geological structure. This is useful for prediction because fossil occurrences, geological exposure, sampling history, and database coverage are spatially uneven. At the same time, it limits the geological interpretation of the model. A high score cannot be attributed only to the geological variables, because part of the prediction may reflect spatial position. For this reason, coordinate effects are considered carefully during interpretation.

### 3.4.3 Preprocessing workflow

The predictors had different data types and therefore required different preprocessing steps. The preprocessing was implemented as part of the model pipeline so that each training fold learned its preprocessing parameters only from its training data. This avoids using information from validation or test cells during preprocessing.

Numeric predictors were handled with median imputation followed by robust scaling. Median imputation was needed because the numerical Macrostrat age fields `macrostrat_t_age`and `macrostrat_b_age` still contained missing values even within the Macrostrat-supported modeling area. Robust scaling was used to place numeric predictors on a comparable scale while reducing sensitivity to extreme values.

Binary predictors were passed through without scaling or encoding. These variables already represented true-or-false geological indicators and did not require transformation.

The categorical interval predictor `macrostrat_best_int_name` was first imputed with a fixed missing-value label and then encoded with one-hot encoding. The encoder was configured to handle unknown or infrequent categories so that categories absent from a training fold would not cause prediction errors in validation or test data. This is important because the workflow uses spatial validation, and some geological interval names may occur in one part of the study area but not in another.

### 3.4.4 Candidate model families and configuration design

Notebook 02 compared a small set of candidate model families rather than a large unconstrained model search. The candidate families were Logistic Regression, Random Forest, and histogram-based gradient boosting. A dummy classifier was also included as a no-skill reference baseline, but it was not eligible for final model selection.

The three candidate families were chosen to represent different levels of model flexibility. Logistic Regression provides a regularized linear model and serves as a comparatively simple benchmark. Random Forest combines many decision trees and can represent nonlinear relationships and interactions between predictors. Histogram-based gradient boosting is another tree-based approach, but it builds trees sequentially so that each new tree improves the current model. This gave the workflow one linear model family and two nonlinear model families.

The candidate models were evaluated through predefined configuration spaces rather than through one default setting per model family. For Logistic Regression, the regularization strength and class-weight option were varied. For Random Forest, the number of trees was fixed at 400, while maximum tree depth, minimum leaf size, the number of predictors considered at each split, and class weighting were varied. For histogram-based gradient boosting, the search varied the learning rate, number of boosting iterations, tree size, minimum leaf size, L2 regularization, and class weighting.

Class weighting was included because the modeling sample was strongly imbalanced. However, it was not applied automatically. Weighted and unweighted configurations were compared where supported by the estimator. This allowed the spatial validation procedure to decide whether giving more influence to the uncommon positive class improved ranking performance.

The configuration search was staged. The logistic-regression grid was small enough to evaluate completely. The tree-based search spaces were larger, so the initial comparison used reproducible samples from the predefined spaces. This kept the computational workload manageable while still comparing different levels of model complexity and class-imbalance handling.

The initial configuration stage did not automatically exhaust all possible tree-model combinations. Instead, the initial results were later inspected within the development region. A targeted refinement was allowed only when the initial search indicated a specific reason, such as a strong result at the boundary of a tested range or insufficient coverage around a promising configuration. Additional configurations were therefore treated as a methodological refinement step, not as an open-ended search for better test performance. The held-out spatial test region remained unused during both the initial search and any targeted refinement.

The same final predictor set, preprocessing design, modeling sample, and spatial validation structure were used for all candidate configurations. This ensured that model comparisons reflected differences between model families and hyperparameter settings rather than differences in input data or validation design. The spatial validation and evaluation procedure used to compare and refine these configurations is described in the next section.