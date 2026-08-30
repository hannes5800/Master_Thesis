## 4.3 Held-out test performance

After the Random Forest workflow had been selected, it was fitted on the complete development region and evaluated on the held-out southern test region. The test region had not been used for preprocessing, model comparison, hyperparameter refinement, or final configuration selection. It therefore provides a separate regional evaluation of the selected workflow.

Table 4 summarizes the performance in the held-out southern test region. The selected workflow achieves an Average Precision of 0.1988. This is clearly above the no-skill reference of 0.0267, which corresponds to the positive-cell share in the held-out region. Held-out Average Precision was therefore about 7.44 times the reference value. The held-out ROC-AUC was 0.8666, compared with the no-skill reference of 0.5.

Both metrics are also higher than their development-region cross-validation means of 0.1216 for Average Precision and 0.8498 for ROC-AUC. However, this does not mean that performance generally improves on unseen data. Performance differs among the spatial development folds, so the held-out result should also be considered in relation to this regional variation.

<Table 4: table_04_held_out_test_performance_summary.md>

Figure 5 compares Average Precision across the five development validation folds and the southern test region. Each regional value is shown together with its own positive-cell share, which provides the corresponding no-skill Average Precision reference.

<Figure 5: average_precision_against_baseline_for_regions.svg>

Average Precision varies across the spatial regions. The five development folds ranged from 0.0882 to 0.1957, while the southern test region reached 0.1988. The held-out value was therefore higher than the development-region mean but only about 0.0032 above the strongest development fold. This shows that the comparatively high held-out result was similar to a performance result that has already been seen in one development fold.

All six regions achieve Average Precision above their own positive-share reference. The southern test region result therefore provides evidence that the selected workflow retained a useful ranking performance in this separate region, while also showing that performance varies spatially across the study area.

Figure 6 shows the precision–recall curve for the southern test region. Precision is very high for a small number of the highest-ranked cells, showing that recorded positive cells were concentrated at the top of the ranking. 

<Figure 6: precision_recall_curve_test_region.svg>

However, precision drops quickly as recall increased, because more background-candidate cells are included. The curve nevertheless remains above the positive-share reference of 0.0267 for almost the entire recall range, which is consistent with the held-out Average Precision of 0.1988. At very high recall, precision moves closer to the reference level. This means that identifying nearly all recorded positive cells also requires including many background-candidate cells. The ranking is useful overall, but it does not clearly separate positive from background-candidate cells across the entire test region.  

Because background-candidate cells are not confirmed fossil absences, this decline in precision does not show that all highly ranked background cells are incorrect predictions.

The held-out result should be interpreted as evidence of ranking performance in the southern test region under the chosen validation design. It does not represent field validation or an evaluation of the accuracy of the final fossil potential map. These limitations are discussed further in Chapter 5.