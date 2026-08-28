## 3.5 Spatial validation, model selection, and evaluation

The modeling cells are spatially structured, so a random cell-level split could place neighboring cells with similar characteristics in both training and validation data. As discussed in Section 2.3.4, this can lead to overly optimistic estimates of model performance (Roberts et al. 2017: 914-917; Valavi et al. 2019: 225-226). Notebook 02 used two validation levels: spatial cross-validation within a development region for model comparison and final configuration selection, and a separate test region to evaluate this final configuration.

### 3.5.1 Held-out spatial test region

Five fixed candidate regions were compared before the final test region was selected. The candidates were 70 × 70 grid-cell rectangles placed at the center and along the boundaries at the north, east, south, and west of the study area. Their location, number of eligible cells, and positive and background-candidate counts were inspected to ensure that the test region would be useful for a meaningful evaluation while leaving enough data for model development. No model performance was used to select the test region.

The southern candidate shown in Figure 3 was selected as the final test region. It contains 4,900 cells, including 131 positive and 4,769 background-candidate cells. The remaining development region includes 650 positive and 27,986 background-candidate cells, so 28,636 cells overall. After this partition was fixed, the southern test region was excluded from preprocessing, model comparison, hyperparameter refinement, and final configuration selection. It was used only after model selection for held-out evaluation and interpretation.

The test region therefore provides a separate regional evaluation of the selected workflow. However, it represents only one part of the study area and is not an independent field-validation dataset. It is used to examine whether the selected workflow can transfer to a part of the study area that was not used during model development.

<Figure 3: held_out_spatial_test_region.svg>

### 3.5.2 Spatial cross-validation within the development region

Model comparison and hyperparameter refinement were done using spatial cross-validation within the development region. Development cells were grouped into square blocks based on their grid row and column indices. Cells within the same block were always assigned to the same fold. This prevents neighboring cells inside one block from being split between training and validation data. The blocks and their fold assignments within the development region are shown in Figure 4.

<Figure 4: spatial_cross_validation_folds_and_blocks.svg>

Block widths from 10 to 40 grid cells were inspected without fitting any models. After comparing the number of blocks and the distribution of cells and positive cases across provisional folds, a block width of 25 grid cells was selected, which corresponds to approximately 2.5° in each direction. This provided a compromise between spatial separation and usable fold composition.

The blocks were assigned to five folds using `StratifiedGroupKFold` with a fixed random seed. The target labels were used to keep class proportions somewhat similar across folds, while each spatial block remained intact. In each round, four folds were used for training and one for validation. A fold could contain several blocks from different parts of the development region.

This approach keeps nearby cells within the same 25 × 25 block together, but it does not provide a spatial buffer between training and validation blocks. It reduces local mixing compared with random cell-level cross-validation without making the folds completely spatially separated.

### 3.5.3 Evaluation metrics and selection rule 

The evaluation metrics were fixed before model fitting. Average Precision was the primary selection metric because the positive class was small and the main interest was whether positive cells received high scores. ROC-AUC was used as a secondary metric. The reasons for this choice were discussed in Section 2.3.6. A `DummyClassifier` provided the no-skill reference by using the training-fold class proportions, but it was not eligible for final model selection.

Candidate configurations were ranked mainly by mean Average Precision across the five spatial folds. ROC-AUC and fold-to-fold variation were used as supporting information. A difference of at most 0.001 in mean Average Precision was treated as a practical tie. Within this tolerance, a simpler configuration could be preferred even if its mean Average Precision was slightly lower. The tolerance was a simple decision rule, not a statistical confidence interval.

### 3.5.4 Model comparison and targeted refinement

The 54 initial candidate configurations were first evaluated using the fixed development-region folds. Based only on these results, targeted refinements were then performed for each model family. Logistic Regression was extended beyond one regularization boundary, the remaining predefined Random Forest combinations were completed, and Histogram-Based Gradient Boosting received a small local refinement around its strongest initial configuration. The held-out test region was still not used during this refinement search stage.

In total, the formal search compared 91 candidate configurations: 54 in the initial stage and 37 in the targeted refinement stage. The `DummyClassifier` is not included in this count. The highest mean Average Precision was achieved by a Random Forest with unrestricted tree depth. A second Random Forest with a maximum depth of 24 scored only 0.0004 lower and therefore fell within the 0.001 practical-tie tolerance. This depth-limited model was selected because it restricts model complexity, while achieving almost the same cross-validation performance.

After this formal model selection, a small number of further configurations were explored to test whether any of these would lead to clearly better results. These checks were not part of the formal model-selection procedure. In this exploratory search, one additional Random Forest setting had a slightly higher mean Average Precision, but the improvement was mainly driven by one fold and showed greater fold-to-fold variation. This exploratory search did not change the previous model-selection process or the final selected model configuration.

### 3.5.5 Held-out evaluation and predictor-importance analysis

After model selection, a new copy of the selected pipeline was fitted on the complete development region. This learned the preprocessing parameters and fitted the Random Forest using the development data only. The pipeline was then applied unchanged to the southern test region. Model performance in this test region was also evaluated using Average Precision and ROC-AUC, and the results are reported in Chapter 4. No predictor, preprocessing rule, model family, or hyperparameter was changed after the test results were inspected.

Permutation importance was then calculated on the test region using Average Precision as the scoring metric. Each of the 27 original predictors was shuffled 20 times while the fitted pipeline remained unchanged. Importance was calculated before preprocessing at the original-predictor level, so the categorical interval predictor was evaluated as one predictor rather than as separate encoded columns. The resulting values describe how strongly the fitted model relied on each predictor in the southern test region. They do not represent general geological importance.