# 4 Results

This chapter presents the results of the spatial fossil potential modeling workflow. It first summarizes the modeling and evaluation sample and then presents the model comparison, held-out test performance, predictor contributions, final fossil potential map, stability comparison, and high-potential background candidates.

## 4.1 Modeling and evaluation sample

Table 2 summarizes the grid cells used for modeling and evaluation. The complete study grid contains 36,800 cells, of which 33,536 had Macrostrat support and were eligible for modeling. The remaining 3,264 cells stayed part of the study area but were not modeled and did not receive fossil potential scores.

<Table 2: table_02_final_modeling_and_evaluation_sample_summary.md>

The eligible modeling sample contained 781 positive cells and 32,755 background-candidate cells. Positive cells therefore represented about 2.33% of the modeled sample, which shows the strong class imbalance that was considered when the evaluation metrics were chosen.

The 3,264 cells without Macrostrat support included two positive cells and 3,262 cells without retained target occurrences. These cells were outside the modeled area because the required geological information was unavailable. Therefore, they did not receive a fossil potential score and should not be interpreted as low-potential areas.

The 33,536 eligible cells were divided into a development region and the southern test region. The development region contained 28,636 cells, including 650 positive and 27,986 background-candidate cells. The test region contained 4,900 cells, including 131 positive and 4,769 background-candidate cells. Model comparison and configuration selection used only the development region, while the southern region was used after model selection for the held-out evaluation.

These two data partitions have different roles in the following results. Development-region results describe model comparison and selection, while the southern test region provides the separate regional evaluation of the selected workflow. The final fossil potential map presented later is based on a workflow fitted on all eligible cells. It is therefore a mapping output rather than another performance evaluation.