Anemone et al. 2011
Atterholt et al. 2018
Ault et al. 2025
Barber et al. 2022
Barbet-Massin et al. 2012
Bell and Chiappe 2022
Block et al. 2016
Bounding Box Map: https://bounding.online/?minLat=%2233%22&maxLat=%2249%22&minLng=%22-125%22&maxLng=%22-102%22 -> Figure 1
Breiman 2001
Burk 2023
Clarke 2004
Davis and Goadrich 2006
Dean et al. 2025
Foote and Miller 2007
Friedman 2001
International Commission on Stratigraphy 2026: https://stratigraphy.org/chart/ 
Kaur et al. 2024
Kelly and Šavrič 2020
Macrostrat Geologic Units Map API (n.d.): https://macrostrat.org/api/v2/geologic_units/map -> Table 1
Macrostrat Lithology Definitions (n.d.): https://macrostrat.org/api/v2/defs/lithologies -> Table 1
Macrostrat Lithology Definitions Data (n.d.): https://macrostrat.org/api/v2/defs/lithologies?all -> Table 1
Martin et al. 2012
O’Connor 2022
Oschmann 2026
PBDB Data Service Documentation. List of fossil occurrences (n.d.): https://paleobiodb.org/data1.2/occs/list
PBDB Occurrence Data Service (n.d.): https://paleobiodb.org/data1.2/occs/list.json?base_name=Dinosauria%5EAves&interval=Mesozoic&timerule=major&lngmin=-125.0&lngmax=-102.0&latmin=33.0&latmax=49.0&cc=US&show=coords%2Cclassext%2Cident%2Cloc%2Ctime%2Cstrat%2Clith%2Cenv%2Cref%2Ccoll&vocab=pbdb&order=id -> Table 1
Peters and McClennen 2016
Peters et al. 2018
Phillips et al. 2009
rmacrostrat Map-Field Documentation (n.d.): https://rmacrostrat.palaeoverse.org/reference/get_map_outcrop.html -> Table 1
Roberts et al. 2017
Saito and Rehmsmeier 2015
Starrfelt and Liow 2016
Uhen et al. 2013
Uhen et al. 2026
Upchurch and Chiarenza 2024
Valavi et al. 2019
Wadoux et al. 2021
Wang and Stone 2019
Wills et al. 2018
Wisz and Guisan 2009
Wu et al. 2025

General Python Statement: The computational workflow was implemented in Python. The Python packages used by the scripts and notebooks are documented in the accompanying `requirements.txt` file in the project repository. Individual package documentation is only listed in the references where it is explicitly cited in the thesis text, captions, or appendix.
All references for Table 1

| Table 1 fields                                                     | Recommended `Reference` wording                                                                              |
| ------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------ |
| Grid fields (`cell_id` through `centroid_lat`)                     | **Own construction**                                                                                         |
| `n_target_occurrences`, `has_target_record`, `target_label`        | **Own derivation from PBDB occurrence data (PBDB Data Service, n.d.)**                                       |
| `macrostrat_t_age`, `macrostrat_b_age`, `macrostrat_best_int_name` | **Macrostrat field documentation (rmacrostrat, n.d.)**                                                       |
| `n_macrostrat_units`, `has_macrostrat_record`                      | **Own derivation from Macrostrat map data (Macrostrat, n.d.)**                                               |
| Four age-overlap fields                                            | **Own derivation from Macrostrat age data and ICS v2026/06 (International Commission on Stratigraphy 2026)** |
| `n_lith_ids`                                                       | **Own derivation from Macrostrat lithology data (Macrostrat, n.d.)**                                         |
| Three lithology-class fields                                       | **Own derivation from Macrostrat lithology definitions (Macrostrat, n.d.)**                                  |
| Thirteen lithology-type fields                                     | **Own derivation from Macrostrat lithology definitions (Macrostrat, n.d.)**                                  |
