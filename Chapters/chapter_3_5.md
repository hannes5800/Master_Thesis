## 3.5 Spatial validation, model selection, and evaluation

The modeling sample consists of spatially arranged grid cells. Neighboring cells may share similar coordinates, geological properties, exposure patterns, sampling history, and fossil-record structure. A random split of individual cells could therefore place very similar nearby cells into both training and validation data and lead to overly optimistic performance estimates. For this reason, the workflow used spatial validation rather than ordinary random cross-validation. Notebook 02 defined two validation levels, which are a contiguous held-out test region and spatial cross-validation within the remaining development region. 

### 3.5.1 Held-out spatial test region

The first validation level was a contiguous spatial test region. This region was kept separate from preprocessing decisions, model-family comparison, hyperparameter tuning, targeted refinement, and final configuration selection. It was used only once, after the final model configuration had already been selected.

Several possible held-out regions were inspected before the final test region was chosen. The decision considered the region's position, size, number of positive cells, number of background-candidate cells, and the remaining development data. The final held-out region was placed along the southern part of the modeled area. It contains 4,900 cells, including 131 positive cells and 4,769 background-candidate cells. On the other side, the remaining development region contains 28,636 cells, including 650 positive cells. The final spatial split into development region and held-out southern test region is illustrated in Figure 2.

<Figure 2: final_held_out_spatial_test_region.svg>

This design creates a stricter test than a random split because the test cells form a coherent spatial region. The held-out region is therefore used to examine whether the selected workflow can transfer to a part of the study area that was not used during model development. At the same time, it is still only one spatial test region. Its results should therefore be interpreted as performance in this specific held-out region, not as a complete guarantee of transferability to every possible part of the Western United States.

### 3.5.2 Spatial cross-validation within the development region

The second validation level was spatial cross-validation within the development region. This level was used for model comparison, hyperparameter tuning, and targeted refinement. The development cells were grouped into square spatial blocks based on their grid row and column indices. All cells in the same block were kept together in the same validation fold. This prevents neighboring cells inside one block from being split between training and validation data. The logic of dividing the development region into blocks and assigning the blocks to the validation folds is shown in Figure 3.

<Figure 3: final_spatial_cross_validation_folds.svg>

Several block sizes were inspected before the final size was selected. The block-size choice had to balance two goals. Small blocks provide many groups, but they allow validation cells to remain close to training cells. Large blocks provide stronger regional separation, but they reduce the number of groups and can make the fold composition depend too strongly on a few positive-rich blocks. The selected block width was 25 grid cells, corresponding to approximately 2.5° in each direction. No model performance was used to select the block size. 

The development region was then divided into five spatial cross-validation folds. In each round, four folds were used for training and one fold was used for validation. The fold assignment used the spatial block identifiers as groups, so each block remained intact. The assignment also used the target labels to keep the proportion of positive and background-candidate cells reasonably balanced across folds. Each fold contained several spatial blocks, and a fold could include blocks from different parts of the development region. 

This validation design is not a perfect substitute for independent field validation, but it is more appropriate than random cell-level cross-validation for this thesis. It evaluates ranking performance under spatial separation and reduces the risk that the model appears strong only because validation cells are very close to training cells.

### 3.5.3 Evaluation metrics and selection rule

The evaluation metrics were fixed before model fitting. Average Precision was used as the primary model-selection metric because positive cells were rare in the modeling sample. Average Precision evaluates how well positive cells are ranked toward the top of the score distribution while considering the precision-recall trade-off. This matches the aim of fossil-potential mapping, where the highest-ranked cells are especially important.

ROC-AUC was used as a secondary metric. It measures how often positive cells receive higher scores than background-candidate cells across possible score thresholds. However, it was not used as the primary criterion because the large background class can make ROC-based performance appear more favorable even when precision among the highest-scoring cells remains limited. The dummy classifier provided a no-skill reference, but it was not eligible for final selection. 

Candidate configurations were ranked primarily by mean spatial-cross-validation Average Precision across the five development folds. The workflow also considered fold-to-fold variation and ROC-AUC as supporting information. Differences smaller than 0.001 Average Precision were not treated as strong evidence that the numerically higher configuration was practically better. Configurations within this tolerance were treated as a practical-tie set, allowing a simpler configuration to be preferred when predictive performance was nearly identical. 

### 3.5.4 Model comparison and targeted refinement

The model-comparison workflow was staged. First, the predefined initial configurations were evaluated with the fixed spatial cross-validation folds. The initial stage compared the model families and their main hyperparameter settings under the same predictor set, preprocessing design, modeling sample, and validation structure.

After the initial search, the development-region results were inspected to decide whether a targeted refinement was needed. Refinement was not performed simply to increase the number of model fits. It was only allowed when the initial search showed a specific methodological reason, such as a strong result at the boundary of a tested range or limited coverage around a promising configuration. The held-out test region remained unused during both the initial search and the refinement stage. 

The targeted refinement was model-specific. Logistic Regression received a small extension beyond one tested regularization boundary. Random Forest completed the previously unevaluated combinations from its predefined grid. Histogram-based gradient boosting received a compact local refinement around its strongest initial configuration. All refined configurations were new, valid, and distinct from the initial search. 

The final selected configuration was a Random Forest model. The strict highest Average Precision configuration left tree depth unrestricted, while the selected configuration limited the maximum depth to 24. Both configurations were within the practical-tie tolerance and used the same number of trees, minimum leaf size, predictor-sampling rule, and class-weight setting. The depth-limited configuration was selected because it achieved almost the same spatial cross-validation performance while imposing a clearer complexity restriction.  

### 3.5.5 Held-out evaluation and predictor-importance analysis

After the final configuration was selected, a new copy of the complete selected pipeline was fitted on all development-region cells. This fit learned the preprocessing steps and the Random Forest model from the complete development region. The fitted pipeline was then applied unchanged to the held-out southern test region. No preprocessing rule, predictor, model family, or hyperparameter was revised after the held-out results were inspected. 

The held-out evaluation used the same main metrics as the development-region comparison: Average Precision and ROC-AUC. The held-out scores were also used for threshold-based curves and regional interpretation. These results are reported in Chapter 4, where they are interpreted as evidence about the selected workflow's ranking performance in the held-out southern region.

Permutation importance was calculated on the held-out region to examine which original predictors contributed most strongly to Average Precision. Each original predictor was shuffled while the fitted development-region pipeline remained unchanged. This was repeated 20 times per predictor. The procedure was applied at the original-predictor level rather than to all transformed model-input columns, so that categorical interval information was assessed as one predictor rather than as many separate one-hot-encoded columns. The resulting values describe predictive reliance in the held-out region. They are not causal effects and should not be interpreted as general measures of geological importance. 