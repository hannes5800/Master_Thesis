# 6 Conclusion

This final chapter summarizes the main findings and contributions of the thesis, describes the key limitations, and suggests possible directions for future work.

## 6.1 Summary of the thesis contribution

This thesis developed and evaluated a reproducible spatial machine-learning workflow for mapping relative non-avian dinosaur fossil potential in the Western United States. The workflow combines public PBDB occurrence records with Macrostrat geological information in a grid-based presence-background dataset. It compares selected machine-learning models using spatial validation and produces a final fossil potential map for the Macrostrat-supported study area. The resulting scores are interpreted as relative fossil potential rather than absolute probabilities of fossil occurrence.

The main contribution of the thesis is methodological. It shows how public fossil and geological data can be combined in a reproducible and transparent workflow, how modeling can be performed when true fossil absence data are unavailable, and how spatial validation and additional ranking comparisons can support a cautious interpretation of the results. The workflow does not replace geological expertise or field validation, but it provides a data-driven basis for further investigation.

## 6.2 Main findings

The first main finding is that PBDB and Macrostrat data can be integrated into a reproducible grid-based modeling dataset. Each grid cell provided a common spatial unit for combining fossil occurrences with geological information. Of the 36,800 study-area cells, 33,536 had the required Macrostrat support for modeling. This shows that the two public data sources can be combined at a broad regional scale, although geological coverage is not complete.

The second main finding is that the selected Random Forest workflow produced a useful relative ranking under the presence-background design. Its mean spatial cross-validation Average Precision was 0.1216 compared with a no-skill reference of 0.0227. In the held-out southern test region, Average Precision reached 0.1988 compared with a positive-share reference of 0.0267, while ROC-AUC was 0.8666. These results show that recorded positive cells generally received higher scores than background-candidate cells, although the two groups were not completely separated.

The third main finding is that performance depended on the spatial validation region. Results varied across the five development folds, while the held-out southern region performed slightly better than the best development fold. This showed that the workflow could transfer to a separate part of the study area, but it did not show that performance is generally better on unseen data. It also does not prove that the final map is accurate in practice because no field research was included.

The fourth main finding is that the workflow relied on both geological and spatial information. Longitude, Macrostrat top age, Macrostrat interval name, organic lithology, and latitude were the strongest predictors in the permutation-importance analysis for the southern test region. Geological age was therefore important for the ranking, but the strong contribution of longitude and latitude also shows that the final map reflects broad spatial structure and is not a purely geological fossil potential map.

The fifth main finding is about the final fossil potential map and the high-potential background candidates. The final and comparison surfaces showed good overall rank agreement, with a Spearman correlation of 0.9229. However, agreement was lower among the very highest-ranked cells. The shared top-10% rankings contained 1,920 background-candidate cells, while the stricter top-5% group contained 558 cells. These areas can be prioritized in further research because they rank highly under both scoring approaches, but they remain background candidates and the higher scores are not absolute probabilities of fossil occurrence.

## 6.3 Limitations and outlook

The results remain limited by the data and modeling design. PBDB records do not provide complete information about where dinosaur fossils are present or absent. The model therefore distinguishes recorded positive cells from background-candidate cells, but it does not identify true fossil presence or absence. At the same time, the centroid-based Macrostrat representation and the 0.1° grid simplify local geological variation. Including coordinates as predictors also means that the final ranking reflects broad spatial structure in addition to geological information. The final fossil map showed that high-potential background candidates were generally located close to known occurrence records. Since longitude and latitude were important predictors, the coordinates may have contributed to this pattern.

Future work could improve the workflow by adding features that describe fossil discovery conditions more directly, such as land cover, erosion, outcrop exposure, accessibility, and sampling effort. More detailed geological information, alternative grid designs, and different background strategies could also be tested. These changes would help to evaluate how sensitive the results are to the methodological choices made in this thesis.

Finally, independent validation, like expert review, other fossil locality data, or targeted field surveys, could test whether the high-potential background cells are useful for fossil discovery. Until then, the final map should only be used as a relative ranking for further investigation.