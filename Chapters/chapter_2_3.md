## 2.3 Presence-background modeling, background selection, and spatial model evaluation

### 2.3.1 Presence-background modeling

The modeling task in this thesis uses presence-background data rather than presence-absence data. Presence-absence data contain locations classified as presences or absences. In contrast, presence-background data contain known presence locations and additional background locations whose true presence or absence status is unknown (Wang and Stone 2019: 73-74). In this thesis, positive grid cells contain recorded non-avian dinosaur occurrences. Background cells contain no recorded target occurrence, but they are not confirmed fossil absences.

This distinction is important for fossil-potential modeling. PBDB provides records of fossils that have been discovered and documented, but it does not provide systematic presence-absence information for every grid cell. A cell without a recorded non-avian dinosaur occurrence may truly contain no target fossils, but it may also contain fossils that have not been discovered or recorded. Treating all such cells as confirmed absences would therefore be misleading. This supports the use of a presence-background design (Kaur et al. 2024: 2-3; Wills et al. 2018: 191-192).

Presence-background methods are widely used in species distribution modeling when reliable absence data are not available. Wang and Stone (2019) show that the methods they examine can estimate relative probability or intensity of presence from presence-background data. Estimating absolute probability generally requires additional information or assumptions, such as knowledge of prevalence (Wang and Stone 2019: 73-78).

This distinction affects the interpretation of the models in this thesis. The models are trained to distinguish grid cells with recorded target occurrences from selected background cells based on the chosen predictors. They are not interpreted as estimating the true probability that a dinosaur fossil occurs in a cell. Phillips et al. (2009: 185-186) also explain that a model trained with presence-background data distinguishes recorded presence locations from background locations, rather than true presences from true absences. The output of this thesis is therefore a relative fossil-potential score based on the selected predictors, background strategy, and spatial resolution.

### 2.3.2 Background selection and pseudo-absence strategy

Because background cells are not true absences, their selection is an important modeling decision. Which background cells are actually used in the modeling task determines which cells the recorded occurrence cells are compared with. A background drawn from the entire study area creates a different modeling problem from a background restricted to geologically relevant areas. The choice therefore affects both what the model learns and how its predictions should be interpreted.

Background selection is related to the use of pseudo-absences in species distribution modeling, but the two terms are not identical. Pseudo-absences are artificial absence-like observations used when reliable absences are unavailable. Background locations do not imply that the target is absent. Instead, they represent comparison locations whose true status may be unknown (Phillips et al. 2009: 182; Wisz and Guisan 2009: 1-2).

Barbet-Massin et al. (2012) further show that pseudo-absence design can interact with the modeling method. In their simulation, GLM and GAM performed well with large numbers of pseudo-absences, while classification trees, boosted regression trees, and Random Forest performed best when the number of pseudo-absences was closer to the number of presences. Repeated pseudo-absence sampling could also reduce variation when smaller samples were used (Barbet-Massin et al. 2012: 327-328, 331-332). This is relevant to the thesis because different model families are compared using the same dataset. A background design that is optimal for one model may not be optimal for another. At the same time, changing the background cells for every model would also change the comparison data. The final strategy should therefore be applied consistently.

Fossil-potential modeling adds a geological question to background selection. If background cells are sampled from all non-positive cells, the sample may include areas without geologically relevant Mesozoic rocks. Such cells may be very different from the recorded occurrence cells and can make the comparison less focused on the geological conditions that matter for fossil potential. A geologically restricted background would compare recorded occurrences with cells that are more plausible candidates for Mesozoic dinosaur fossils, but it would also reduce the number of background cells used for modeling. This means that a geologically restricted background is not automatically better. It may not be needed at all, depending on the final geological features used for modeling. The final background strategy is therefore an implementation decision that is explained in Chapter 3.

Fossil-potential modeling adds a geological aspect to background selection. If background cells are sampled from all non-positive cells, the sample may include areas without geologically relevant Mesozoic rocks. Such cells may be very different from the recorded occurrence cells and can make the comparison less focused on the geological conditions that matter for fossil potential. A geologically restricted background would instead limit the comparison to cells that are more plausible candidates for Mesozoic dinosaur fossils. However, this restriction is not automatically better because it depends on the modeling goal and on which geological information is already included in the features. The selected background strategy and its implementation are explained in Chapter 3.

### 2.3.3 Sampling bias and target-group background

Background selection is also affected by sampling bias. Presence records provide information not only about the fossil occurrence pattern, but also about where observations have been collected and stored in a database. If occurrence records are spatially biased while background locations are sampled differently, the model may partly learn patterns of sampling effort rather than the differences in geological suitability (Phillips et al. 2009: 181-183).

One approach for reducing this problem is target-group background. Instead of sampling background locations randomly across the study area, records from a broader group of taxa are used to represent where sampling has taken place. This approach assumes that the broader group was collected or observed in similar ways to the target species. Phillips et al. (2009) found that target-group background improved model performance across the methods they tested, especially when sampling bias was strong (Phillips et al. 2009: 182-183, 190-193).

Barber et al. (2022) provide a more recent evaluation of target-group background using MaxEnt. The uncorrected models in their study often reflected sampling effort more than underlying habitat suitability. This bias was reduced by using a background based on records from a broader group of taxa. However, the method sometimes overcorrected in poorly sampled areas. For this reason, the authors emphasize that the target group must be chosen carefully and should reflect similar sampling processes (Barber et al. 2022: 128-131, 138-139).

Target-group background is therefore a possible way to address sampling bias, but its use requires assumptions about whether the broader group reflect the same sampling process as the target records. For fossil data, these assumptions may be difficult to justify because different fossil groups can be collected, identified, and recorded under different conditions. The background strategy used in this thesis is explained in Chapter 3.

### 2.3.4 Spatial autocorrelation and spatial validation

Spatial fossil-potential modeling must also address spatial structure in the data. Nearby grid cells may share similar characteristics, such as geology, depositional history, exposure conditions, land cover, and sampling history. As a result, observations close to each other are often more similar than observations farther apart. This spatial autocorrelation can create problems for model evaluation because random train-test splits may place very similar nearby cells in both the training and test sets (Roberts et al. 2017: 913-914; Valavi et al. 2019: 225-226).

Roberts et al. (2017) discuss why this is a problem for model evaluation. If nearby and spatially related observations occur in both the training and test data, the test data are not fully independent from the training data. Internal dependencies can then lead to underestimation of predictive error. As a result, random cross-validation can make model performance appear better than it would be when predicting to spatially separated areas (Roberts et al. 2017: 914-917).

Spatial blocking is one way to reduce this problem. Instead of randomly assigning nearby observations to different folds, spatial blocking keeps geographically separated groups of observations in different training and validation folds. This provides a stronger test of how well the model transfers across space (Roberts et al. 2017: 915, 917). However, spatial blocking also needs to be designed carefully. If different regions contain different predictor conditions, holding out an entire region may force the model to predict on the test data under conditions that are poorly represented in the training data. The resulting evaluation can then test both spatial transfer and extrapolation at the same time (Roberts et al. 2017: 915, 917).

Valavi et al. (2019) provide a practical framework for creating spatially or environmentally separated validation folds. Their blockCV approach includes spatial blocks, spatial buffers, and environmental blocks and can also be used with presence-background data (Valavi et al. 2019: 226-229). These approaches show that the validation design should be chosen according to the spatial structure of the data and the intended prediction task.

Spatial validation is relevant for this thesis because the final model is applied across a large part of the Western United States. Random splits would not be appropriate because they can place nearby cells in both the training and test data. Instead, the evaluation should examine how well the model performs when training and test observations are spatially separated. The spatial test region and cross-validation design used in this thesis are explained in more detail in Chapter 3.

### 2.3.5 Limits of spatial validation and map accuracy interpretation

Although spatial validation is important, it should not be confused with independent map accuracy evaluation. Wadoux et al. (2021) argue that spatial cross-validation should not be used to assess overall map accuracy. They explain that both standard and spatial cross-validation can produce biased estimates of map accuracy, while probability sampling combined with design-based inference can provide unbiased map-accuracy estimates (Wadoux et al. 2021: 2-5).

This distinction is important for the thesis. Spatial validation is used here to evaluate how well the model performs when training and test observations are spatially separated. It does not provide an unbiased estimate of the accuracy of the final fossil-potential map. A separate assessment of map accuracy would require a validation sample that was collected using a probability sampling design. This thesis does not include such independent field validation.

Model evaluation and map interpretation should therefore remain separate. Spatial cross-validation and a spatial test region evaluate model performance under the selected data and validation design. The selected model is then applied to the entire study grid to create the final fossil-potential map. The map should therefore be interpreted as a relative fossil-potential prediction, not as an independently validated map of actual fossil localities.

This distinction also affects the interpretation of high-scoring background cells. A high score means that a background cell has characteristics that the model associates with recorded occurrence cells. It does not show that fossils are actually present in that cell. High-scoring background cells can therefore be interpreted as possible high-potential areas for further investigation, but not as confirmed fossil localities.

### 2.3.6 Model evaluation under class imbalance

The modeling data in this thesis contain fewer recorded positive cells than background cells. This class imbalance affects how model performance should be evaluated. Accuracy can be misleading in an imbalanced dataset because a model may correctly classify many observations from the larger background class while performing poorly on the smaller positive class. For calculating the classification metrics, recorded positive cells are treated as the positive class and background cells as the negative class, although background cells are not confirmed fossil absences. The overall accuracy could still be high because it is defined as follows:

$$\mathrm{Accuracy} = \frac{\mathrm{True\ Positives} + \mathrm{True\ Negatives}}{\mathrm{Total}}$$

Even if the model performs poorly on the smaller positive class, correct classifications in the much larger background class could still result in a high overall accuracy score. Saito and Rehmsmeier (2015) demonstrate this with an example in which accuracy remains unchanged between a balanced and an imbalanced dataset, while precision and several other metrics show a clear decline in performance (Saito and Rehmsmeier 2015: 5-7).

Precision-recall evaluation is useful when the positive class is relatively small. Precision measures the share of observations classified as positive that belong to the positive class, while recall measures the share of positive observations that are identified:

$$\mathrm{Precision} = \frac{\mathrm{True\ Positives}}{\mathrm{True\ Positives} + \mathrm{False\ Positives}}$$
$$\mathrm{Recall} = \frac{\mathrm{True\ Positives}}{\mathrm{True\ Positives} + \mathrm{False\ Negatives}}$$

Saito and Rehmsmeier (2015) show that precision-recall evaluation can reveal performance differences that may be less visible in accuracy or ROC-based evaluation when datasets are imbalanced (Saito and Rehmsmeier 2015: 5-7, 12-14). But in this thesis, these measures refer to positive and background labels. Precision therefore measures the share of predicted positive cells that are recorded positive cells, not the share that truly contain fossils. Average precision summarizes performance across different points of the precision-recall curve and is calculated as:

$$\text{Average Precision} = \sum_n (R_n - R_{n-1})P_n$$

where Pn and Rn represent precision and recall at the n-th threshold. 

Davis and Goadrich (2006) show that ROC and precision-recall curves are mathematically related, but they emphasize that precision-recall curves can provide a clearer view of model performance when the classes are highly imbalanced. In such cases, differences in false-positive predictions may appear small in ROC space because the number of negative observations is large. They also show that a model with a higher ROC-AUC does not necessarily have a higher area under the precision-recall curve (Davis and Goadrich 2006: 1-6).

$$\text{True Positive Rate} = \frac{TP}{TP + FN}$$
$$\text{False Positive Rate} = \frac{FP}{FP + TN}$$
$$\text{ROC-AUC} = \int_0^1 \text{TPR}(\text{FPR})\text{ }d(\text{FPR})$$

The interpretation of precision-recall performance also depends on the proportion of positive and background classes in the data. Precision-recall results should therefore be interpreted within the selected background and validation design rather than compared directly across differently constructed datasets (Saito and Rehmsmeier 2015: 7).

For this thesis, this supports the use of average precision as the main comparison metric, together with precision-recall evaluation. ROC-AUC is used as a secondary metric. The metrics are interpreted as distinguishing recorded positive and background cells, not confirmed fossil presences and confirmed fossil absences.

### 2.3.7 Machine learning model families

The thesis compares a small set of machine-learning model families rather than a large collection of algorithms. This is an intentional choice. The main methodological challenge is not to test as many models as possible, but to construct a reproducible dataset, define an appropriate background strategy, apply spatial validation, and interpret the results cautiously. A limited model set keeps the comparison focused and easier to interpret.

Logistic Regression serves as a simple baseline model. It is a standard method for binary classification, and multiple logistic regression can use several predictor variables to estimate the probability of one of two classes (Ault et al. 2025: 274-275, 304). In species distribution modeling, logistic regression is also used when presence data are combined with absence or pseudo-absence data (Wisz and Guisan 2009: 2). For this thesis, Logistic Regression provides a comparison for the more flexible tree-based models. Because the response classes in this thesis are recorded positive and background cells, its output is not interpreted as the true probability of fossil occurrence. If the tree-based models perform clearly better, this suggests that they capture predictive patterns that the logistic model does not. If performance is similar, the simpler model may already capture much of the pattern.

Random Forest is included as a tree-based ensemble method. Breiman (2001: 5-6) defines Random Forests as collections of randomized tree-structured classifiers whose predictions are combined through voting. For this thesis, Random Forest provides a more flexible comparison point than Logistic Regression. Breiman (2001: 23-24) also describes feature importance measures that evaluate how model performance changes when information from individual predictors is disrupted. This feature importance describes the fitted model and should not be interpreted as evidence of a causal relationship.

Gradient boosting is included as a second tree-based ensemble approach. Friedman (2001) describes gradient boosting as a method that builds an additive model step by step. In tree-based gradient boosting, new trees are added sequentially to improve the current model according to a selected loss function (Friedman 2001: 1189-1195). This differs from Random Forest, which combines many randomized trees rather than building the ensemble sequentially. Gradient boosting also requires choices about parameters such as the number of iterations, learning rate, and tree size. These parameters can affect model performance and should therefore be selected carefully (Friedman 2001: 1203-1206, 1215-1216).

The final implementation details, including the exact estimators, preprocessing, class-imbalance handling, hyperparameter search spaces, and interpretation tools, are described in Chapter 3. In Chapter 2, the purpose is only to justify why these model families are appropriate candidates for the modeling problem.

### 2.3.8 Implications for this thesis

The methodological background described in this section leads to several decisions for the thesis. First, the dataset is treated as presence-background data, not presence-absence data. This means that the model compares recorded occurrence cells with selected background cells, and all predictions must be interpreted in relative terms.

Second, background selection is an important modeling decision. The background sample defines which cells are used for comparison with the positive class and affects both model performance and map interpretation. For this reason, the final background strategy is explained in Chapter 3 and is treated as a modeling decision that requires careful consideration.

Third, biases in the fossil record must be considered. Recorded dinosaur occurrences reflect not only the underlying fossil distribution, but also preservation, exposure, collection, and database recording. Sampling-context variables must therefore be constructed without target leakage.

Fourth, spatial validation is necessary because random splitting can produce overly optimistic results when nearby cells are similar. However, spatial validation does not provide an independent evaluation of overall map accuracy. The final map remains a relative fossil-potential map, not a field-validated fossil occurrence map.

Fifth, model evaluation should use metrics that match the data structure and research goal. Because the modeling data contain fewer recorded positive cells than background cells, average precision is used as the main comparison metric together with precision-recall evaluation. ROC-AUC is used as a secondary metric, while accuracy is not used as a main evaluation metric. These metrics distinguish recorded positive cells from background cells.

These methodological choices provide the transition from the literature review to the practical workflow in Chapter 3. The next chapter describes how the study area, data sources, grid construction, occurrence filtering, feature engineering, background selection, model comparison, and validation design are implemented in this thesis.