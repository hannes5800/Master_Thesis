## 4.3 Held-out test performance

After the selected Random Forest workflow had been fixed, it was evaluated once on the held-out southern test region. This region had not been used for preprocessing decisions, model comparison, hyperparameter refinement, or final configuration selection. The test result therefore provides the main independent regional evaluation of the selected workflow.

The held-out performance is summarized in Table 4. The selected workflow achieved an Average Precision of 0.1988 in the held-out test region. This is clearly above the no-skill reference of 0.0267, which corresponds to the positive-cell share in the held-out region. The held-out Average Precision is therefore about 7.44 times the no-skill reference. This means that the model ranked positive cells much closer to the top of the held-out score distribution than a model without useful predictor information.

<Table 4: table_04_held_out_test_performance_summary.md>

The held-out ROC-AUC was 0.8666. This value is also well above the no-skill reference of 0.5. It indicates that positive cells tended to receive higher fossil-potential scores than background-candidate cells across the held-out region. Together, Average Precision and ROC-AUC show that the selected workflow transferred successfully to the separate southern test region under the chosen validation design.

Figure 4 compares the held-out Average Precision with the development-fold results and their no-skill references. This comparison is important because the test result should not be interpreted only as one isolated number. The held-out Average Precision is higher than the development cross-validation mean, but this does not mean that model performance generally improves on unseen data. Spatial difficulty varies between regions, and the test region has its own fossil-occurrence density and geological structure. The held-out positive share is also slightly higher than the development-region positive share, which raises the Average Precision reference level.

<Figure 4: average_precision_against_baseline_for_regions.svg>

The result therefore supports the selected workflow, but it should still be interpreted with caution. It provides evidence that the model can rank recorded positive cells above background-candidate cells in one spatially separate test region. It does not prove that the final fossil-potential map is field-accurate, and it does not validate all high-scoring background cells as fossil-bearing. As discussed in the methodological background, spatial validation evaluates transfer within the available dataset and validation design, but it is not the same as independent map accuracy assessment. The held-out result is therefore best interpreted as regional predictive evidence for the selected workflow, not as direct confirmation of fossil presence in the mapped high-potential areas.
