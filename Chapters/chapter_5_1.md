# 5 Discussion

This chapter discusses the results of the thesis in relation to the research questions from Chapter 1.4, the methodological design, and the related work introduced in Chapter 2. The results are not interpreted as evidence of true fossil presence or absence. Instead, they are discussed as outcomes of a reproducible presence-background workflow that combines public PBDB occurrence data, Macrostrat-derived geological information, spatial predictors, and spatially aware validation.

The discussion first combines the findings in relation to the five research questions. It then interprets the final fossil-potential surface, relates the workflow to previous fossil-potential and geospatial modeling studies, discusses methodological limitations, and outlines practical implications and possible directions for future work.

## 5.1 Results in relation to the research questions

### 5.1.1 Integration of PBDB and Macrostrat data

The first research question asked how PBDB occurrence records and Macrostrat geological data can be integrated into a reproducible grid-based presence-background dataset for non-avian dinosaur fossil-potential modeling. The thesis shows that this integration is possible through a fixed spatial grid, documented data snapshots, explicit occurrence filtering, and centroid-based geological feature construction.

The workflow first transformed the study area into a regular 0.1° longitude-latitude grid. This grid provided a common spatial unit for combining fossil occurrence records and geological information. PBDB records were audited before target-label construction, so that avian-related records and ichnotaxon or form-taxon records were excluded from the primary target set. The retained target records were then assigned to grid cells, producing positive cells where at least one retained target occurrence was present and background-candidate cells where no retained target occurrence was recorded.

Macrostrat information was integrated through centroid queries for all grid cells. The resulting geological information was simplified into a compact set of predictor candidates, including unit age bounds, Mesozoic interval-overlap indicators, lithology class and type indicators, and a categorical interval-name predictor. This approach made it possible to connect fossil occurrence data and geological context at grid-cell level while keeping the workflow reproducible.

At the same time, the integration remains a simplification. PBDB occurrence records are not systematic survey observations, and Macrostrat centroid queries do not capture all geological variation within each grid cell. The resulting dataset is therefore not a complete representation of fossil-bearing geology in the Western United States. It is a reproducible modeling dataset under a certain methodology with respect to spatial, taxonomic, temporal, and geological assumptions.

### 5.1.2 Model performance under the presence-background design

The second research question asked how well selected spatial machine-learning models can distinguish grid cells with recorded non-avian dinosaur occurrences from selected background cells under the chosen presence-background design. The model comparison showed that the selected Random Forest workflow performed better than the no-skill baseline under spatial cross-validation and in the held-out southern test region.

In the development region, the selected Random Forest achieved a mean spatial-cross-validation Average Precision of 0.1216 and a mean ROC-AUC of 0.8498. Its Average Precision was clearly above the no-skill reference, but it was not close to perfect. This result indicates that the model learned useful structure from the available spatial and geological predictors, while also showing that the task remained difficult.

The held-out test result gave stronger evidence for spatial transfer because the southern test region was not used for preprocessing decisions, model comparison, hyperparameter refinement, or final configuration selection. In this region, the selected workflow achieved an Average Precision of 0.1988 and a ROC-AUC of 0.8666. The held-out Average Precision was about 7.44 times the regional no-skill reference. This shows that the model ranked recorded positive cells substantially higher than a non-informative model in this separate region.

However, these results must be interpreted within the presence-background design. A background-candidate cell is not a confirmed fossil absence. Therefore, the model is not learning a clear distinction between fossil-bearing and fossil-free cells. It is learning differences between cells with recorded target occurrences and cells without retained target records in the selected PBDB snapshot. For this reason, the reported performance supports relative fossil-potential ranking but not true fossil-presence classification.

### 5.1.3 Interpretation of spatial validation

The third research question asked how model performance under spatially aware validation should be interpreted in relation to the intended use and limitations of the fossil-potential map. The results show that spatial validation is useful for evaluating transfer within the available dataset, but it does not provide independent field validation of the final map.

The validation design was stricter than a random cell-level split. The held-out test region formed one contiguous southern region for testing, while model selection was performed only within the remaining development region using spatial cross-validation. This reduced the risk that the model would appear successful only because nearby, potentially highly similar cells were split between training and validation data.

The held-out test result supports the selected workflow because the model transferred successfully to one separate spatial region. However, the held-out region is still only one part of the Western United States study area. Its result cannot guarantee that the same performance would occur in every other possible region or under a different spatial split. Spatial difficulty varies between regions because geology, fossil occurrence density, exposure, and sampling history are spatially different.

The production-diagnostic comparison adds more context for interpretation. The final production surface and the diagnostic surface agreed strongly at the overall rank level, but their highest-ranked cells did not overlap completely. This supports the broad stability of the fossil-potential pattern while showing that individual high-ranking cells should be interpreted carefully. The diagnostic comparison is therefore a useful stability check, but it does not replace the held-out evaluation and does not prove field accuracy.

### 5.1.4 Predictor contribution and model behavior

The fourth research question asked which spatial and geological predictors contribute most to the selected model's fossil-potential ranking in the held-out test region. The held-out permutation-importance analysis showed that the strongest contributions came from longitude, Macrostrat top age, the categorical Macrostrat interval name predictor, organic lithology, and latitude.

This result indicates that the selected workflow relied on both spatial structure and geological context. The importance of `macrostrat_t_age` and `macrostrat_best_int_name` is consistent with the temporal focus of the thesis, because the target group is limited to Mesozoic non-avian dinosaurs. Geological age information is expected to help distinguish cells that resemble known occurrence cells from cells with less relevant geological context.

The importance of longitude and latitude is also important. It shows that the model did not rely only on geological variables. Instead, it also used broad spatial position. This can improve prediction because fossil occurrences, geological units, exposure conditions, sampling history, and database coverage are spatially structured. However, it limits direct geological interpretation. A fossil-potential score does not only rely on lithology or geological age when coordinate predictors are included.

The permutation-importance values should therefore be interpreted as measures of predictive reliance in the held-out southern test region. They are not causal effects and should not be treated as universal measures of geological importance. Correlated predictors can substitute for each other, and the measured importance of a predictor depends on the fitted model, the held-out region, and the other predictors available to the model.

The permutation-importance values show how much the model relies on each predictor in the held-out southern test region. They do not show causal effects or general geological importance because correlated predictors can partly replace each other and a predictor’s importance depends on the fitted model, the test region, as well as the other predictors available to the model.

### 5.1.5 Robust high-potential background candidates

The fifth research question asked which areas are identified as relatively high-potential background regions and how these areas should be interpreted given the limitations of the fossil record, data sources, and modeling approach. The thesis addressed this question by identifying robust high-potential background candidates. These are modeled background-candidate cells that ranked highly in both the final production surface and the diagnostic surface.

The robust top 10% definition resulted in 1,920 background-candidate cells, while the stricter robust top 5% definition led to 558 background-candidate cells. These candidates were not selected only from the final production map. They had to be background-candidate cells and had to rank highly under both scoring approaches. This made the candidate definition more defensible than selecting the highest production scores alone.

The robust candidates had much higher production and diagnostic percentiles than the overall modeled background-candidate set, and they also showed smaller production-diagnostic rank differences. This indicates that they are not only high-ranking, but also comparatively stable between the two surfaces. They are therefore useful as model-based priorities for further inspection.

However, the candidate interpretation must remain cautious. The nearest-positive-distance diagnostic showed that robust candidates are generally much closer to retained positive cells than the full modeled background-candidate set. This means that they are strongly associated with the existing fossil-occurrence structure. This is expected because the workflow is designed to identify cells that resemble known occurrence cells. At the same time, it means that the candidate map should not be interpreted as independent evidence for entirely new fossil provinces.

The robust background candidates are therefore best understood as data-driven potential rankings. They identify cells without retained PBDB target records that are consistently ranked highly by the workflow. They do not prove fossil presence, and they require expert geological assessment, local data, and ideally field validation before they could support claims about actual fossil localities.