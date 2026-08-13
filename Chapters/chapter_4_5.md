## 4.5 Final fossil-potential surface

The final production workflow generated fossil-potential scores for all 33,536 eligible modeling cells. These are the cells for which Macrostrat returned the geological information required by the selected workflow. The score distribution is summarized in Table 6.

<Table 6: table_06_production_score_distribution_summary.md>

The production scores cover a wide range. The minimum score is 0.0017, the median score is 0.0710, and the maximum score is 0.9632. The mean score is 0.1681, which is higher than the median. This indicates a right-skewed distribution in which many cells receive relatively low scores, while a smaller group of cells receives substantially higher scores. The quantiles support this interpretation: the highest 10% of modeled cells begin at a score of about 0.5193, and the highest 1% begin at about 0.8420. No modeled cell receives an exact score of zero or one.

Figure 6 shows the final fossil-potential surface without recorded occurrence markers. This is the main production map. The map shows a strongly structured spatial pattern rather than an even distribution of fossil-potential scores across the study area. Higher scores occur mainly in bands and clusters in the interior and eastern part of the Western United States study area. In contrast, much of the western and coastal part of the grid receives lower scores or is not modeled.

<Figure 6: final_fossil_potential_map_without_occurrences.svg>

The not-modeled areas must be interpreted separately from low-scoring areas. Low-scoring cells are cells that received a production score and were ranked relatively low by the fitted workflow. Not-modeled cells did not receive a score because they lacked Macrostrat support in the modeling workflow. They should therefore not be read as areas of low fossil potential. They are outside the supported modeling domain of the final model.

The spatial structure of Figure 6 is important for interpretation. The map does not show an independently measured probability that fossils are present in each grid cell. It shows how the final fitted workflow ranks Macrostrat-supported cells using the selected spatial and geological predictors. The regional pattern may therefore reflect geological age and lithology information, but it may also reflect broad spatial structure learned through the coordinate predictors. This is consistent with the held-out permutation-importance result, where both coordinate variables and Macrostrat-derived geological age information contributed to ranking performance.

Figure 7 shows the same production surface with recorded positive cells added as spatial reference markers. Many retained positive cells occur within or near higher-scoring regions. This is expected because the production workflow was fitted on all eligible modeling cells, including the modeled positive cells shown in the overlay. The overlay is therefore not an additional validation result. Its purpose is to show how the final score surface relates spatially to the PBDB-derived occurrence structure.

<Figure 7: final_fossil_potential_map_with_occurrences.svg>

The two positive cells without Macrostrat support are shown separately in Figure 7. They remain part of the complete target-label surface, but they were outside the eligible modeling sample and therefore did not receive production scores. This reinforces the distinction between the complete study grid, the modeled domain, and the not-modeled cells.

Overall, the final fossil-potential surface identifies a structured relative ranking of Macrostrat-supported grid cells. The map is useful for identifying areas that the fitted workflow considers more similar to recorded non-avian dinosaur occurrence cells. However, the scores should not be interpreted as calibrated fossil-presence probabilities, and the map should not be treated as a field-validated fossil-locality map. Its interpretation remains tied to the presence-background design, the public PBDB and Macrostrat data sources, the 0.1° grid, and the selected spatial and geological predictors.
