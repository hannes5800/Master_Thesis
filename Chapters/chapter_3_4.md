## 3.4 Modeling sample, predictors, and preprocessing

The initial modeling dataset described in Section 3.3 contains the complete study grid. Notebook 02 therefore first defines the cells eligible for model development and evaluation, followed by the final predictor set, preprocessing workflow, and candidate model configurations. This distinction is necessary because the models use Macrostrat-derived geological information, which is not available for every grid cell.

### 3.4.1 Eligible modeling sample and background strategy

The eligible modeling sample was restricted to grid cells for which Macrostrat returned at least one geological unit. This rule retained 33,536 cells and excluded 3,264 cells without Macrostrat records. The excluded cells were not interpreted as low-potential locations. They were excluded because the required unit-level geological information was not available for these cells. Within the eligible sample, cells without a retained target occurrence remained background-candidate cells.

This led to 781 positive cells and 32,755 background-candidate cells that could be used for modeling. Two additional positive cells from the complete grid had no Macrostrat record and were therefore part of the excluded group. They remained documented as positive cells and were not reclassified as background-candidate cells. Like all other excluded cells, they also received no fossil potential score. Figure 2 visualizes the complete study grid and distinguishes eligible positive cells, eligible background-candidate cells, and cells excluded because no Macrostrat record was available.

<Figure 2: Spatial distribution of the eligible modeling sample and cells excluded because no Macrostrat record was returned. Eligible cells are separated into positive and background-candidate cells, while the two excluded positive cells are shown separately. Own illustration based on the thesis grid, PBDB target labels, and Macrostrat query results.>

All 32,755 eligible background-candidate cells were retained, so no random background subsampling was applied. This keeps the modeling sample deterministic and preserves the complete Macrostrat-supported modeling area. The background was also not restricted to cells with predefined geological properties. Such a restriction would use some of the same geological information that the models are intended to learn and would therefore define part of the expected geological favorability before model fitting. Using the same complete background sample for all model families also keeps their comparison based on the same cells.

A target-group background was not used either. Target-group approaches require records from a broader group that can represent comparable sampling effort and collection processes (Phillips et al. 2009: 183, 193; Barber et al. 2022: 138-139). No information about these processes were found, which is why no target-group background was used for this thesis. 

Positive cells represent about 2.3% of the eligible modeling sample. The resulting class imbalance is addressed through the evaluation metrics and through weighted and unweighted model configurations described below.

### 3.4.2 Final predictor set

The final predictor set was derived from the 38 columns in the initial modeling dataset. Unique identifiers, target-related fields, as well as the grid metadata columns `row`, `col`, `lng_min`, `lng_max`, `lat_min` and `lat_max` were excluded from the predictor matrix. This prevents target leakage and avoids passing fields to the model that are only needed for validation, mapping, or reproducibility.

The field `has_macrostrat_record` was also removed from the final predictor set. It was important for defining the eligible modeling area. After this restriction was applied, every remaining cell of the eligible modeling dataset had a Macrostrat record. The variable therefore became constant within this dataset and could no longer distinguish between cells.

The final predictor set contained 27 predictors. Six were numeric: `centroid_lng`, `centroid_lat`, `n_macrostrat_units`, `n_lith_ids`, `macrostrat_t_age`, and `macrostrat_b_age`. Twenty were binary geological predictors: four age-overlap indicators, three lithology-class indicators, and thirteen lithology-type indicators. The categorical predictor `macrostrat_best_int_name` was also retained.

Centroid longitude and latitude were intentionally retained as predictors. Their inclusion allows the models to learn not only geological relationships but also spatial structure. This may reflect regional geology, exposure, sampling history, database coverage, or other spatially structured processes. For this reason, the resulting model is not purely geological, and high scores cannot be attributed only to geological predictors.

### 3.4.3 Preprocessing workflow

The predictors had different data types and therefore required different preprocessing steps. The preprocessing was implemented as part of the model pipeline so that each training fold learned its preprocessing parameters only from its training data. This avoids using information from validation or test cells during preprocessing.

Numeric predictors were handled with median imputation followed by robust scaling. Median imputation was needed because the numerical Macrostrat age fields `macrostrat_t_age` and `macrostrat_b_age` still contained missing values within the eligible modeling area. Robust scaling was used to place numeric predictors on a comparable scale while reducing sensitivity to extreme values.

The categorical interval predictor `macrostrat_best_int_name` was first imputed with a fixed missing-value label and then one-hot encoded. Categories occurring in fewer than 10 training cells were grouped as infrequent, and the encoder was set up to handle categories not observed during fitting. These preprocessing steps were fitted only on the training data in each spatial validation round.

Binary predictors were passed through without scaling or encoding because they contained complete Boolean values and required no additional preprocessing.

### 3.4.4 Candidate model families and configuration design

The methodological motivation for the three model families is described in Section 2.3.7. Notebook 02 implemented Logistic Regression, Random Forest, and Histogram-based Gradient Boosting as candidate model families. A `DummyClassifier` was evaluated on the same spatial folds as a no-skill baseline but was not eligible for final model selection.

The candidate models were evaluated through predefined configuration spaces rather than through one default setting per model family. For Logistic Regression, the regularization strength and class-weight option were varied. For Random Forest, the number of trees was fixed at 400, while maximum tree depth, minimum leaf size, the number of predictors considered at each split, and class weighting were varied. For Histogram-Based Gradient Boosting, the search varied the learning rate, number of boosting iterations, tree size, minimum leaf size, L2 regularization, and class weighting.

The initial comparison contained 54 candidate configurations. All 12 Logistic Regression combinations were evaluated, while 18 Random Forest and 24 Histogram-Based Gradient Boosting configurations were sampled from the predefined parameter spaces using a fixed random seed. Weighted and unweighted configurations were included for every model family. Logistic Regression and Histogram-Based Gradient Boosting used `balanced` as the weighted option, while Random Forest used `balanced_subsample`.

The configuration search was staged. For Logistic Regression, the number of configurations was small enough to evaluate completely. The tree-based search spaces were larger, so the initial comparison used reproducible samples from these spaces. This kept the computational workload manageable while still comparing different levels of model complexity and class-imbalance handling.

After the initial results were evaluated within the development region, additional configurations were planned only when there was a specific reason, such as a strong result at the boundary of a tested range or limited coverage around a promising configuration. Evaluating more configurations was therefore a potential methodological refinement step, not an unlimited search for better test performance. The held-out spatial test region remained unused during both stages.

The same final predictor set, preprocessing design, modeling sample, and spatial validation structure were used for all candidate configurations. This ensured that model comparisons reflected differences between model families and hyperparameter settings, not differences in input data or spatial validation design. The spatial validation and evaluation process used to compare and refine these configurations is described in the next section.