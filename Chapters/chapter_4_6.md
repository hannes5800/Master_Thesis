## 4.6 Stability comparison

The final fossil potential surface was compared with the comparison surface based on out-of-sample scores to examine the stability of the final ranking. The results are summarized in Table 7 and shown spatially in Figure 10.

<Table 7: table_07_final_vs_comparison_stability_overview.md>

The two surfaces show strong overall agreement in their rankings. The Spearman rank correlation is 0.9229. The Pearson correlation between the raw scores is slightly lower at 0.8694. This is not unusual because the final and comparison scores were produced by differently fitted models and do not need to share the same raw score scale.

The mean absolute difference between the two percentile rankings is 0.0803, corresponding to about 8.0 percentile points, while the median absolute difference is 0.0563, or about 5.6 percentile points. Overall, 45.7% of modeled cells differ by no more than five percentile points and 72.8% differ by no more than ten percentile points. The rankings are therefore broadly similar across most modeled cells, although they are not identical.

The highest-ranked cells were compared by selecting the top-10%-ranked and top-5%-ranked cells from each surface and then calculating their overlap. Each top-10% group contains 3,354 cells, of which 2,322 occur in both surfaces. This corresponds to an overlap of 69.2% and a Jaccard similarity of 0.529. For the top-5% groups, 759 of 1,677 cells overlap, corresponding to 45.3% and a Jaccard similarity of 0.292. Agreement was therefore stronger for the broader top-10% group than for the highest-ranked top-5% group. 

Figure 10 maps the difference between the final and comparison percentile ranks for each modeled cell. Most cells show relatively small differences, which is consistent with the overall rank agreement. Larger differences occur in spatially distributed clusters rather than forming one single regional pattern. Positive values indicate cells ranked higher in the final surface, while negative values indicate cells ranked higher in the comparison surface.

<Figure 10: final_vs_comparison_percentile_difference_map.svg>

Differences between the two surfaces are expected because the final scores come from one workflow fitted on all eligible cells, while the comparison scores combine out-of-fold scores from the development region with the held-out scores from the test region. The stability comparison therefore shows whether these different fitting approaches produce similar relative rankings.

Overall, the comparison of the full rankings shows that both scoring approaches rank cells similarly. However, agreement decreases for the most highly ranked cells, especially for the top-5% group. The final map is therefore broadly stable under this comparison, but which cells belong to the highest-ranked groups is more sensitive to the fitted model used. 