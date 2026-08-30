## 4.4 Predictor contribution in the held-out region

Permutation importance was used to examine how strongly the selected workflow relied on each of the 27 original predictors when ranking cells in the held-out southern test region. Table 5 summarizes the 27 ranked predictors, while Figure 7 visualizes the results.

<Table 5: table_05_held_out_permutation_importance_predictors.md>
<Figure 7: permutation_importance_test_region.svg>

The largest mean decreases in held-out Average Precision can be observed for longitude (0.0454), Macrostrat top age (0.0448), and the categorical best interval-name predictor (0.0392). All 20 permutations of each of these predictors reduce Average Precision. The next highest mean decreases are found for the organic lithology type (0.0242) and latitude (0.0225). The organic-lithology predictor reduces performance in all 20 repetitions, and latitude in 19 of 20 repetitions.

Several additional geological predictors have smaller positive mean importance values. These include Mesozoic interval overlap (0.0179), siliciclastic lithology (0.0134), the number of lithology identifiers (0.0115), Macrostrat bottom age (0.0106), and Cretaceous interval overlap (0.0101).

The predictors with the highest permutation importance include both spatial coordinates and geological information. Especially longitude and latitude show that the workflow relies on spatial position as well as geological predictors in the held-out region. At the same time, the high importance of Macrostrat top age and interval name shows that geological age information also contributes strongly to the ranking.

The comparatively high importance of `type_organic` shows that this lithology indicator also contributes to the held-out ranking. However, permutation importance only describes model reliance within this fitted workflow rather than general geological importance. Organic lithology should therefore not be interpreted as generally important for fossil occurrence.

Figure 7 also shows that several predictors have mean importance values close to zero or slightly below zero. These predictors do not show a clear contribution to held-out Average Precision under this permutation analysis. This does not mean that they are geologically irrelevant in general, because the importance values depend on the fitted workflow, the other available predictors, and the held-out region.

Overall, this shows show that the selected workflow relies most strongly on a combination of spatial position and Macrostrat-derived age information in the southern test region, with additional contributions from selected lithological predictors. As mentioned before, these results describe predictor reliance within this fitted workflow and should not be interpreted as general geological importance for fossil occurrence.