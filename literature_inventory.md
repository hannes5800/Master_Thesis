# Literature Inventory

## Thesis

**A Spatial Machine Learning Approach to Dinosaur Fossil Potential Mapping in the Western United States**

## Purpose

This document is a working literature inventory for the master thesis. It organizes known, bookmarked, uploaded, and newly searched sources by thesis function.

It is not the final literature review or final reference list. The status fields distinguish sources already used in the drafted thesis or Notebook 01 from sources that remain relevant for Notebook 02, the Results and Discussion chapters, or optional later use. Exact bibliographic metadata, page references, URLs, access dates, and software versions must still be verified before final submission.

## Priority labels

| Label | Meaning |
| --- | --- |
| Core | Very likely to be cited and should be understood carefully. |
| Important | Likely to be cited, but only relevant sections may require detailed reading. |
| Supporting | Useful for a specific claim, limitation, or implementation detail. |
| Optional | Keep available, but only read or use if a concrete need appears. |
| Exclude | Do not use as a thesis source. |

---

# 1. Fossil locality prediction and related work

| Source | Type | Priority | Availability / status | Likely thesis use | Next action |
| --- | --- | ---: | --- | --- | --- |
| Burk — *Cedar Mountain Formation predictive model* | Journal article / case study | Core | Used in drafted thesis text | Related work; comparison with suitability-based fossil locality prediction in the Western United States | Verify final bibliographic metadata and cited page references |
| Anemone et al. — *Finding Fossils in New Ways* | Journal article | Core | Available for the related-work chapter; current use should be checked against the Chapter 2 draft | Historical/core example of machine learning for fossil locality prediction | Verify whether it remains cited in the final Chapter 2 draft; otherwise retain as a core backup source |
| Wills et al. — *Predictive modelling of fossil-bearing locality distributions in the Elliot Formation* | Journal article | Core | Used in drafted thesis text | Direct related-work source; fossil locality modelling, spatial prediction, modelling units, and absence limitations | Verify final bibliographic metadata and cited page references |
| Block et al. — *Where to Dig for Fossils* | Journal article | Core | Used in drafted thesis text | Conceptual fossil-prediction source combining biological, taphonomic, and discovery components | Verify final bibliographic metadata and cited page references |
| Kaur et al. — *MaxEnt predictive model for palaeontological sites in the Siwalik Hills* | Journal article | Core / Important | Available for the related-work and background-method discussion; current use should be checked against the Chapter 2 draft | Recent fossil-site prediction study; useful for MaxEnt, background/pseudo-absence discussion, validation, and related work | Verify whether it remains cited in the final Chapter 2 draft; revisit only if needed for Notebook 02 background-method comparisons |
| Emerson et al. 2015 | Journal article | Optional / Supporting | Available as an optional backup source | Additional remote-sensing / fossil-prospectivity example if the related-work section needs more breadth | No current action; retain as optional backup |

---

# 2. Domain background: fossils, taphonomy, dinosaurs, geology

| Source | Type | Priority | Availability / status | Likely thesis use | Next action |
| --- | --- | ---: | --- | --- | --- |
| *Principles of Paleontology* | Textbook | Important / possibly Core for Chapter 2.1 | Targeted material available for the drafted domain-background chapter | Fossil-record incompleteness, preservation, sedimentary rocks, sampling, and absence interpretation | Verify the final cited edition and page references if retained in the thesis |
| *Leben der Vorzeit* | Textbook | Important / Supporting | Available for targeted domain clarification | German-language paleontology background; taphonomy, fossilisation, taxonomy, stratigraphy, and Dinosauria | Revisit only if a specific background claim requires support; remove from the final bibliography if uncited |
| *Evolution der Erde* | Textbook | Important / Supporting | Available for targeted geological background | Geological time, Mesozoic, Triassic/Jurassic/Cretaceous, depositional environments, and palaeogeography | Revisit only if a specific background claim requires support; verify cited edition and pages if used |
| Upchurch & Chiarenza — *A brief review of non-avian dinosaur biogeography* | Review article | Core / Important | Used in drafted thesis text | Non-avian dinosaur scope, Mesozoic context, sampling bias, fossil-record patchiness, and palaeobiogeography | Verify final bibliographic metadata and cited page references |
| Starrfelt & Liow 2016 — *How many dinosaur species were there?* | Journal article | Important | Available for Results/Discussion | Dinosaur-specific fossil-record incompleteness and sampling-bias discussion | Revisit when interpreting dinosaur fossil-record bias and uncertainty |
| Dean et al. 2025 — *The structure of the end-Cretaceous dinosaur fossil record in North America* | Journal article | Important / possibly Core for discussion | Used in drafted thesis text and retained for Results/Discussion | North American dinosaur fossil-record structure; geological outcrop and land-cover effects on detection | Verify existing page references and revisit when interpreting model limitations |
| Dunhill 2012 — rock outcrop area as palaeontological sampling proxy | Journal article | Important / Supporting | Available for Results/Discussion | Supports discussion that rock exposure/outcrop can be an imperfect sampling proxy | Revisit when discussing geological exposure and sampling bias |
| Dunhill et al. 2014 — rock-record bias and common-cause effects | Journal article | Supporting / Important | Available for Results/Discussion | Nuanced fossil richness, rock-record, and sampling-bias source | Revisit only if the Discussion needs a more detailed rock-record-bias argument |
| Raja et al. 2022 — colonial history and global economics distort deep-time biodiversity | Journal article | Supporting / Important | Available for Results/Discussion | Broader fossil-data bias source; useful for acknowledging research-history and socioeconomic bias | Revisit during the limitations and Discussion chapters |

---

# 3. PBDB and Macrostrat data sources

| Source | Type | Priority | Availability / status | Likely thesis use | Next action |
| --- | --- | ---: | --- | --- | --- |
| Uhen et al. 2026 - PBDB User Guide Version 2.0 | Documentation / user guide | Core | Used in Notebook 01 and drafted Chapter 3 | PBDB query documentation, taxonomic filtering, `Dinosauria^Aves`, dynamic-database behavior, audit fields, and citation/retrieval-date requirements | Verify final guide version, URL, access date, and all cited page references |
| Uhen et al. 2013 - From Card Catalogs to Computers: Databases in Vertebrate Paleontology | Documentation / user guide | Core | Used in Notebook 01 and drafted Chapter 3 | PBDB query documentation, taxonomic filtering, `Dinosauria^Aves`, dynamic-database behavior, audit fields, and citation/retrieval-date requirements | Verify final guide version, URL, access date, and all cited page references |
| Peters & McClennen 2016 — PBDB API paper | Journal article / database paper | Core | Used in drafted Chapter 3 | Technical PBDB API citation; supports reproducible data acquisition and the PBDB data model | Verify final bibliographic metadata and cited page references |
| Peters et al. 2018 — Macrostrat platform paper | Journal article / database paper | Core | Used in drafted Chapter 3 | Main Macrostrat data-source citation; geological data integration and spatial/geochronological rock data | Verify final bibliographic metadata and cited page references |
| Official Macrostrat documentation | Online documentation | Core / Important | Used in Notebook 01 and drafted Chapter 3 | API endpoint behavior, geologic-unit fields, standardized lithology definitions, and interpretation of Macrostrat outputs | Record the exact official URLs and access dates in the final bibliography |
| rmacrostrat `get_map_outcrop` documentation | Package documentation | Supporting / Important | Used for field interpretation in revised Notebook 01 and Chapter 3.3.3 | Supports the interpretation of `lith` as source-derived text and `liths` as standardized lithology identifiers | Keep the exact page URL and access date; label it explicitly as rmacrostrat documentation |
| Macrostrat lithology definitions endpoint / lexicon | Official online documentation and API vocabulary | Core for Section 3.3.3 | Used in revised Notebook 01 and drafted Chapter 3.3.3 | Defines standardized lithology `name`, `type`, `group`, and `class`; supports construction and selection of class- and type-level lithology features | Record the endpoint and/or lexicon URL, access date, and exact thesis use |

---

# 4. Presence-background, pseudo-absence, and sampling bias

| Source | Type | Priority | Availability / status | Likely thesis use | Next action |
| --- | --- | ---: | --- | --- | --- |
| Wang & Stone 2019 — presence-background data | Journal article | Core / Important | Available for Notebook 02 and later methodology writing | Defines and explains presence-background data; supports distinction from presence-absence modelling and cautious score interpretation | Revisit before finalizing the background strategy and corresponding Chapter 3 wording |
| Phillips et al. 2009 — sample selection bias and presence-only models | Journal article | Core | Available for Notebook 02 and Results/Discussion | Supports spatial sampling bias and target-group background logic | Revisit before deciding whether sampling-informed background is used |
| Barbet-Massin et al. 2012 — selecting pseudo-absences | Journal article | Core / Important | Available for Notebook 02 | Classic source for pseudo-absence/background selection and sample-size decisions | Revisit before fixing the primary background strategy and sampling ratio |
| Barber et al. 2022 — target-group backgrounds | Journal article | Important | Available for Notebook 02 and Results/Discussion | More recent source on target-group backgrounds and bias correction | Revisit after Phillips and Barbet-Massin if a target-group or sampling-informed background is considered |
| Wisz et al. 2009 or similar pseudo-absence sensitivity source | Journal article | Important / Supporting | Available as a supporting source if included in the downloaded literature set | Supports the claim that pseudo-absence/background strategy can affect predictions | Use only if a background sensitivity analysis or stronger methodological justification is included |
| Hanberry et al. 2012 / Senay et al. 2013 | Journal articles | Optional | Optional backup sources | Alternative pseudo-absence generation strategies | No current action; use only if the background-method section needs additional alternatives |

---

# 5. Spatial validation and spatial-unit issues

| Source | Type | Priority | Availability / status | Likely thesis use | Next action |
| --- | --- | ---: | --- | --- | --- |
| Roberts et al. 2017 — cross-validation strategies for structured data | Journal article | Core | Available for Notebook 02 and later methodology writing | Main citation for spatial/block cross-validation and avoiding optimistic random cross-validation under spatial autocorrelation | Revisit before defining spatial blocks, folds, and the held-out region |
| Valavi et al. 2019 — blockCV | Journal article / software paper | Important | Available for Notebook 02 | Practical spatial and environmental blocking reference, especially from species-distribution modelling | Revisit when translating the spatial-validation principle into an implementable split design |
| Wadoux et al. 2021 — spatial CV caveat for map accuracy | Journal article | Important caveat / Supporting | Available for Notebook 02 and Results/Discussion | Balancing source: spatial CV assesses spatial generalization but does not provide independent final map-accuracy validation | Revisit when writing validation limitations and interpreting the final map |
|Kelly and Šavrič 2020 — area and volume computation of longitude-latitude grids | Technical / geospatial source | Supporting | Relevant limitation already reflected in the drafted spatial-framework text | Supports the limitation that longitude-latitude grid cells are not equal-area | Verify exact citation metadata and page reference if retained |
| Buzzelli 2019 — Modifiable Areal Unit Problem | Article / review | Supporting / Optional | Available as an optional limitation source | Supports general caution that spatial aggregation units can affect results | Use only if MAUP is explicitly discussed in the final thesis |

---

# 6. ML models, metrics, and interpretability

| Source | Type | Priority | Availability / status | Likely thesis use | Next action |
| --- | --- | ---: | --- | --- | --- |
| Breiman 2001 — Random Forests | Journal article | Important | Available for Notebook 02 and model-method writing | Standard citation for the Random Forest model family | Revisit method essentials after the final candidate model set is confirmed |
| Friedman 2001 — Greedy Function Approximation / Gradient Boosting Machine | Journal article | Important | Available for Notebook 02 and model-method writing | Standard citation for gradient boosting | Revisit method essentials after the final boosting implementation is confirmed |
| scikit-learn `HistGradientBoostingClassifier` documentation | Online documentation | Supporting | Available online for Notebook 02 implementation | Implementation-specific support for the selected histogram-based gradient-boosting classifier, if used | Consult only if this estimator is retained; record scikit-learn version and access date |
| Davis & Goadrich 2006 — relationship between PR and ROC curves | Conference paper | Core / Important | Available for Notebook 02 and evaluation-method writing | Supports precision-recall evaluation under class imbalance and the relationship between PR and ROC curves | Revisit before fixing the final metric set |
| Saito & Rehmsmeier 2015 — PR plots more informative than ROC for imbalanced data | Journal article | Core / Important | Available for Notebook 02 and evaluation-method writing | Strong support for PR-based evaluation under class imbalance | Revisit before confirming Average Precision / PR-based evaluation as the primary metric |
| Ault et al. 2025 — logistic regression | Book | Important | Available for Notebook 02 and model-method writing | General explanation and technical support for logistic regression | Read the relevant overview before drafting the final logistic-regression method description |
| Flach & Kull 2015 — Precision-Recall-Gain curves | Conference paper | Optional / Advanced | Available as an optional advanced metric source | Advanced metric nuance; probably unnecessary unless the evaluation section becomes more detailed | No current action; retain as optional backup |
| Molnar — *Interpretable Machine Learning* | Online book | Important | Available for Notebook 02, Results, and Discussion | Practical source for permutation importance, partial dependence, ALE, SHAP, and model-agnostic interpretation | Use only for interpretation methods that are actually implemented; cite exact chapter and access date |
| scikit-learn permutation importance documentation | Online documentation | Supporting | Available online for Notebook 02 implementation | Implementation-specific support and warnings about feature importance | Consult only if permutation importance is implemented; record version and access date |
| Altmann et al. 2010 — permutation importance | Journal article | Optional / Technical | Available as an optional technical source | Stronger academic support for permutation importance | Use only if the interpretability section requires a more technical citation |
| SHAP-specific tutorial/source | Journal article / tutorial | Optional | Not currently needed | Only needed if SHAP is actually implemented | Do not add or read unless SHAP becomes part of the final workflow |

---

# 7. Optional, excluded, and personal-reference sources

| Source | Type | Priority | Availability / status | Likely thesis use | Decision |
| --- | --- | ---: | --- | --- | --- |
| Digital Atlas of Ancient Life | Educational website | Supporting / Optional | Available as an optional educational source | Accessible support for fossils, geologic time, and fossil groups | Use only if a specific credible page is needed; otherwise omit from the final bibliography |
| Paleontological Society Educational Resources | Educational website | Optional | Available as an optional educational source | General orientation | Probably not needed as a thesis citation |
| OneZoom Tree of Life Explorer | Interactive website | Optional | Available for personal reference | Personal understanding of taxonomy and the tree of life | Do not rely on it for thesis claims |
| *Data Engineering for Data Science* | Book | Optional | Available as a personal or implementation reference | Possible data-pipeline background | Likely not needed as a thesis citation |
| *Python Data Science Handbook* | Book | Optional | Not uploaded | Personal coding reference | Keep for coding help, not thesis citation |
| *Principles of Data Science* | Textbook | Optional | Not uploaded | General data-science concepts | Likely not needed |

---

# Remaining literature tasks

Most major source categories are now covered. The remaining tasks concern sources needed for Notebook 02, Results/Discussion, and final citation verification rather than basic source discovery.

| Topic | Current status | Remaining action |
| --- | --- | --- |
| PBDB data source and API | Implemented in Notebook 01 and documented in drafted Chapter 3 using the PBDB User Guide, endpoint documentation, and Peters & McClennen 2016 | Verify final query URL, guide/endpoint URLs, access dates, bibliographic metadata, and cited pages |
| Macrostrat data source and lithology definitions | Implemented in revised Notebook 01 and documented in drafted Chapter 3 using Peters et al. 2018, official documentation, rmacrostrat documentation, and the lithology definitions | Preserve exact endpoint/lexicon URLs, field interpretation, access dates, and final bibliography details |
| Geologic time boundaries | Operational boundaries fixed and used in Notebook 01 and Chapter 3.3.3 | Verify the final ICS chart URL, version `v2026/06`, access date, and bibliography entry |
| Presence-background modelling | Core sources identified; label interpretation is already established, while the final background design remains open | Revisit Wang & Stone and the background-method literature before Notebook 02 fixes the modelling domain and background strategy |
| Pseudo-absence/background selection | Core sources identified | Use Phillips, Barbet-Massin, Barber, and supporting sources to justify one primary background strategy and any limited sensitivity analysis |
| Sampling/discovery bias | Core and supporting sources identified | Select only the most relevant sources when interpreting PBDB coverage, fossil-record bias, geological exposure, and research-history effects |
| Spatial validation | Core sources identified | Revisit Roberts, Valavi, and Wadoux before defining the held-out region, spatial blocks, folds, and validation wording |
| Imbalanced metrics | Core sources identified | Revisit Davis & Goadrich and Saito & Rehmsmeier before the final metric set and model-selection rule are fixed |
| ML model-family references | Core model sources available | Finalize the estimator set first, then keep the theoretical descriptions concise and implementation-specific details versioned |
| Interpretability | Suitable sources available | Use only sources for methods actually implemented; add no SHAP-specific source unless SHAP is selected |
| Degree-based grid limitation | Limitation drafted and supporting source identified | Verify the final citation and page reference if retained |
| Additional fossil-prediction studies | Core related-work set is sufficient; Emerson remains optional | Avoid expanding the section unless a clear conceptual gap appears |
| Final bibliography quality control | Working inventory is comprehensive but not yet the final reference list | Remove uncited optional sources at the end and verify all author names, years, titles, journals, pages, URLs, access dates, and software versions |

---

# Bibliography table

This table is a working source-use overview, not the final bibliography. The final reference list will include only sources actually cited in the thesis. Exact bibliographic metadata, page numbers, URLs, access dates, and software versions must be checked during final writing.

| Source | Batch / Type | Priority | Main thesis role | Main chapters | Citation / use notes |
| --- | --- | ---: | --- | --- | --- |
| Approved thesis proposal | Planning document | Core | Official scope, motivation, approved methodology, study area, and data sources | 1, 3 | Internal basis; cite only if institutionally appropriate |
| Five-month work plan | Planning document | Supporting | Project schedule, workflow logic, and implementation order | Internal, 3 | Planning document, not thesis theory |
| Methodological decisions document | Planning document | Core | Fixed and open methodological decisions: grid, target group, presence-background framing, candidate models, and validation | 3 | Living basis for methodology consistency; updated after revised Notebook 01 |
| Repository/reproducibility setup | Planning document | Supporting | Folder structure, reproducibility principles, and raw-snapshot logic | 3, Appendix | Useful for the reproducibility section and repository documentation |
| Thesis structure / TOC document | Planning document | Core | Chapter organization and writing logic | All | Continue using as writing roadmap |
| API feasibility check files | Implementation evidence | Core | Early PBDB/Macrostrat feasibility, counts, grid feasibility, and suspect records | Internal, Appendix | Superseded by the finalized Notebook 01 workflow for thesis claims; retain only as development evidence |
| PBDB User Guide / official PBDB documentation | Data-source documentation | Core | PBDB query parameters, taxonomy, reproducibility, audit fields, and current API behavior | 3, Appendix | Used in Notebook 01 and Chapter 3; verify exact version, URLs, access date, and pages |
| Peters & McClennen — PBDB API | Batch 2 | Core | Published source for the PBDB API, data model, and programmatic access | 3 | Used in drafted Chapter 3; verify bibliographic metadata and pages |
| Peters et al. — Macrostrat platform | Batch 2 | Core | Published source for Macrostrat as geological data infrastructure | 3 | Used in drafted Chapter 3; verify bibliographic metadata and pages |
| Official Macrostrat documentation | Data-source documentation | Core | Current endpoint behavior, fields, API parameters, and standardized vocabularies | 3, Appendix | Implementation verified in Notebook 01; record exact URLs and access dates |
| rmacrostrat `get_map_outcrop` documentation | Package documentation | Supporting / Important | Interpretation of `lith` and standardized `liths` fields | 3.3.3, Appendix | Used for revised lithology-field interpretation; cite exact page URL and access date |
| Macrostrat lithology definitions endpoint / lexicon | Official online documentation and API vocabulary | Core for lithology construction | Standardized lithology names, types, groups, and classes | 3.3.3, Appendix | Used in revised Notebook 01; record endpoint/lexicon URL and access date |
| International Commission on Stratigraphy — *International Chronostratigraphic Chart v2026/06* | Online reference standard | Core for time definitions | Official geological time-scale reference for Mesozoic, Triassic, Jurassic, and Cretaceous age ranges | 2.1, 3, Appendix | Used for Macrostrat age-overlap construction; cite exact chart version, URL, and access date |
| Wang & Stone — presence-background data | Batch 2 | Core | Presence-background interpretation and cautious relative-score/intensity wording | 2.3, 3, 5 | Revisit before final background-method and interpretation wording |
| Phillips et al. — sample selection bias / target-group background | Batch 2 | Core | Sampling bias and background-selection logic | 2.3, 3, 5 | Use when deciding and justifying the Notebook 02 background strategy |
| Roberts et al. — cross-validation for structured data | Batch 2 | Core | Spatial/structured validation motivation | 2.3, 3, 5 | Main source for avoiding random CV as the primary validation design |
| Barbet-Massin et al. — pseudo-absence selection | Batch 3 | Core | Pseudo-absence/background sample size and model-family interactions | 2.3, 3 | Revisit before background strategy and sample size are frozen |
| Barber et al. — target-group backgrounds | Batch 3 | Core | Target-group background strengths and risks | 2.3, 3, 5 | Use if sampling-informed background is implemented or discussed as an alternative |
| Valavi et al. — blockCV | Batch 3 | Core | Practical spatial/block CV design | 2.3, 3 | Revisit during spatial-validation implementation |
| Wadoux et al. — spatial CV and map accuracy | Batch 3 | Core | Caution that spatial CV is not independent map-accuracy validation | 2.3, 5 | Important for final validation and map-interpretation wording |
| Wisz & Guisan — pseudo-absence selection | Batch 3 | Supporting / Core | Pseudo-absence selection and model-performance caveats | 2.3, 3 | Use only if additional support or sensitivity discussion is needed |
| Burk — Cedar Mountain Formation suitability model | Batch 1 | Core | Dinosaur/fossil suitability mapping precedent in the Western United States | 2.2, 3.1 | Used in drafted thesis text; verify final metadata and pages |
| Anemone et al. — *Finding Fossils in New Ways* | Batch 1 | Core | GIS, remote-sensing, and predictive fossil-discovery precedent | 2.2 | Check whether it remains cited in the final related-work section |
| Wills et al. — Elliot Formation predictive modelling | Batch 1 | Core | Grid/background-style fossil-locality prediction and absence limitations | 2.2, 2.3, 3.1 | Used in drafted thesis text; verify final metadata and pages |
| Block et al. — *Where to Dig for Fossils* | Batch 1 | Core | Conceptual fossil potential: occurrence, preservation, and discovery/sampling | 2.1, 2.2, 5 | Used in drafted thesis text; verify final metadata and pages |
| Kaur et al. — MaxEnt Siwalik Hills | Batch 1 | Core | Recent fossil-site prediction with MaxEnt and presence-background-like modelling | 2.2 | Check whether it remains cited; revisit only if useful for Notebook 02 comparisons |
| *Principles of Paleontology* | Batch 4 | Core | Fossil-record incompleteness, taphonomy, sedimentary-rock dependence, and sampling | 2.1 | Verify edition and cited pages if retained |
| Upchurch & Chiarenza 2024 — non-avian dinosaur biogeography | Batch 4 | Core | Non-avian dinosaur biogeography, Mesozoic context, palaeogeography, and sampling challenges | 1, 2.1, 5 | Used in drafted thesis text; verify final metadata and pages |
| Starrfelt & Liow 2016 — dinosaur richness and sampling bias | Batch 4 | Core | Dinosaur-specific fossil sampling bias and PBDB-based richness modelling | 2.1, 5 | Revisit during Results/Discussion |
| Dean et al. 2025 — end-Cretaceous North American dinosaur fossil record | Batch 4 | Core | North American dinosaur detection probability, outcrop/land-cover bias, and geological sampling structure | 2.1, 3.1, 5 | Used in drafted text and highly relevant to Discussion; verify pages |
| *Evolution der Erde* | Batch 4 | Supporting | Geological time, Mesozoic periods, stratigraphy, and palaeogeography | 2.1 | Use only where specifically cited; verify edition/pages |
| *Leben der Vorzeit* | Batch 4 | Supporting | General palaeontology, fossilisation, taphonomy, and Dinosauria overview | 2.1 | Use only where specifically cited; verify edition/pages |
| Davis & Goadrich 2006 — PR and ROC curves | Batch 5 | Core | PR versus ROC relationships and evaluation under skew | 2.3, 3, 4 | Revisit before final metric selection |
| Saito & Rehmsmeier 2015 — PR plot and imbalanced datasets | Batch 5 | Core | PR plots under imbalance; accuracy and ROC caveats | 2.3, 3, 4 | Main practical support for Average Precision / PR-based evaluation |
| Breiman 2001 — Random Forests | Batch 5 | Core | Random Forest theory, ensemble trees, and robustness | 3 | Use once the final estimator set is confirmed |
| Friedman 2001 — Gradient Boosting Machine | Batch 5 | Core | Gradient boosting, stagewise additive approximation, learning rate, and tree boosting | 3 | Use once the final boosting implementation is confirmed |
| Ault et al. 2025 — logistic regression | Book | Important | Logistic-regression explanation and technical support | 3 | Read relevant sections before final model-method writing |
| Molnar — *Interpretable Machine Learning* | Online source | Supporting | Permutation importance, PDP/ALE, SHAP, and interpretability caveats | 3, 4, 5 | Use only for methods actually implemented; cite exact chapter and access date |
| scikit-learn documentation | Online source | Implementation | Exact estimator behavior, metrics, parameters, and version-specific implementation | 3, Appendix | Use for implementation details; record package version and access date |
| scikit-learn paper / library citation, if used | Software citation | Core for implementation | Software citation for the scikit-learn package | 3, References | Add the official citation and exact version once the modelling environment is frozen |
| Python package documentation for geospatial/data libraries | Online / software documentation | Supporting | Exact implementation details for pandas, NumPy, GeoPandas, and related packages if cited | 3, Appendix | Cite only where needed; record exact package versions for reproducibility |
| PBDB Occurrences List Endpoint Docs — `https://paleobiodb.org/data1.2/occs/list` | Online reference | Core for query and response parameters | Current PBDB occurrence-query parameters and response fields | 3, Appendix | Used during Notebook 01; record access date and exact query URL |
| Macrostrat `get_map_outcrop` docs - `https://rmacrostrat.palaeoverse.org/reference/get_map_outcrop.html` | Online reference | Supporting / Important for field interpretation | Evidence that `liths` contains standardized lithology identifiers | 3.3.3, Appendix | Used in revised Notebook 01; cite as rmacrostrat documentation with access date |
| Website to use for Figure 1 - https://bounding.online/?minLat=%2233%22&maxLat=%2249%22&minLng=%22-125%22&maxLng=%22-102%22 | Online reference | Important, but only used to visualize the study area in Figure 1 | Visualization | 1.5 | Used in thesis, cite as online reference with access date |

---

# Taxonomic support for avian-related PBDB audit terms

| Source | Type | Priority | Availability / status | Likely thesis use | Next action |
| --- | --- | ---: | --- | --- | --- |
| Wu et al. 2025 — early bird diversification / Mesozoic bird origins | Journal article | Supporting | Used in drafted Chapter 3.3.1 | Supports broader context for Aves, Ornithuromorpha, Enantiornithes, and Mesozoic bird diversification used in the avian-related PBDB audit | Verify final bibliographic metadata and cited pages |
| O’Connor 2022 — Enantiornithes / Mesozoic birds | Review / journal article | Supporting | Used in drafted Chapter 3.3.1 | Supports Enantiornithes as an extinct Mesozoic bird group for the avian-related PBDB audit | Verify final bibliographic metadata and cited pages |
| Bell & Chiappe 2022 — Hesperornithiformes | Review article | Supporting / Important for audit | Used in drafted Chapter 3.3.1 | Supports Hesperornithiformes, Hesperornithes, Hesperornithidae, and Brodavidae as Cretaceous bird-related groups | Verify final bibliographic metadata and cited pages |
| Clarke 2004 — Ichthyornis and Apatornis | Monograph / bulletin | Supporting / Important for audit | Used in drafted Chapter 3.3.1 | Supports Avialae, Ornithurae, and Ichthyornis/Ichthyornithes context | Verify final bibliographic metadata and cited pages |
| Atterholt et al. 2018 — Mirarce and Avisauridae | Journal article | Supporting / Important for audit | Used in drafted Chapter 3.3.1 | Supports Avisauridae and enantiornithine bird context | Verify final bibliographic metadata and cited pages |
| Martin et al. 2012 — Brodavidae | Journal article | Supporting | Used in drafted Chapter 3.3.1 | Supports Brodavidae as a Late Cretaceous diving-bird family | Verify final bibliographic metadata and cited pages |

## Audit term list defined in Notebook 01

avian_search_terms = [
    "Aves",
    "Avialae",
    "Ornithurae",
    "Ornithuromorpha",
    "Enantiornithes",
    "Avisauridae",
    "Hesperornithiformes",
    "Hesperornithes",
    "Hesperornithidae",
    "Ichthyornithes",
    "Brodavidae",
]