# 4 Results

This chapter presents the results of the spatial fossil-potential modeling workflow. The results are interpreted in relation to the presence-background design, the spatial validation strategy, and the limitations of the fossil occurrence and geological data sources. The chapter first summarizes the final modeling and evaluation basis. It then reports model comparison, held-out test performance, predictor contributions, the final fossil-potential surface, the production-diagnostic stability comparison, and the robust high-potential background candidates.

## 4.1 Final modeling and evaluation basis

The final modeling and evaluation basis is summarized in Table 2. This table is important because the results in this chapter do not refer to all grid cells in the same way. The complete study grid contains 36,800 cells, but only cells with at least one Macrostrat record are used for the modeling workflow. Cells without Macrostrat records remain part of the study area, but they are not modeled and do not receive fossil-potential scores.

<Table 2: table_02_final_modeling_and_evaluation_sample_summary.md>

The eligible modeling sample contains 33,536 cells. Of these, 781 are positive cells and 32,755 are background-candidate cells. The positive share of 2.33% is therefore low, which confirms that the modeling task is strongly imbalanced. This imbalance is important for interpreting all later model results. A model can rank many background-candidate cells below positive cells and still achieve only moderate precision among the highest-ranked cells, because positive cells are rare in the modeled domain.

The 3,264 cells without Macrostrat records are handled separately. They include two positive cells and 3,262 background-candidate cells. These cells are not interpreted as low-potential cells. Instead, they are outside the supported modeling domain because the selected geological data source did not provide the minimum unit-level information. In the final maps, these cells should therefore be read as not modeled rather than as areas with low predicted fossil potential.

The eligible modeling sample was divided into a development region and the held-out southern test region. The development region contains 28,636 cells, including 650 positive cells. It was used for spatial cross-validation, model comparison, hyperparameter refinement, and final configuration selection. The held-out test region contains 4,900 cells, including 131 positive cells. It was kept separate until the final selected workflow was evaluated.

This structure affects how the following results should be read. The development-region results show how candidate configurations performed during spatial cross-validation and model selection. The test region results provide a separate regional evaluation of the selected workflow. The production map later uses a final model fitted on all eligible cells, but that map is not itself an independent evaluation result. This distinction between model evaluation and map production is central for interpreting the fossil-potential surface in the later sections.
