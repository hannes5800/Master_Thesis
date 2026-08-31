# 1 Introduction

## 1.1 Motivation and problem context

The fossil record is one of the main sources of evidence for reconstructing the history of life on Earth. Fossils provide information about past organisms, ecosystems, and evolutionary patterns that cannot be observed directly today (Foote and Miller 2007: 1, 29). However, fossil occurrence data are not a complete or evenly distributed record of past life. Fossils are only a small and biased sample of past biodiversity, and their preservation and discovery depend on biological, geological, taphonomic, and human factors (Foote and Miller 2007: 1-2, 29; Starrfelt and Liow 2016: 1-2). As a result, the absence of a fossil record in a particular place does not automatically mean that fossils, or the organisms that produced them, were truly absent there (Foote and Miller 2007: 2).

This limitation is especially relevant for vertebrate fossils such as dinosaurs. Dinosaur fossil occurrences depend on suitable preservation conditions, the later exposure of fossil-bearing rocks, and the ability of researchers to discover and document those fossils. Recorded dinosaur localities therefore reflect not only ancient biological distributions, but also geological, taphonomic, environmental, and human sampling factors (Dean et al. 2025: 1974; Starrfelt and Liow 2016: 1-2). Recent work on the North American dinosaur fossil record shows that factors such as geological outcrop, land cover, and heterogeneous sampling can strongly affect the probability of detecting dinosaur occurrences (Dean et al. 2025: 1979-1981). For this reason, observed dinosaur occurrences should be interpreted as the result of both biological processes and sampling activity.

The Western United States is especially relevant for this study because it includes several well-studied dinosaur-bearing regions and a rich fossil record. For example, the Cedar Mountain Formation in Utah is described as a fossil-rich formation that is important for understanding terrestrial faunal change in North America (Burk 2023: 4-5), while the western margin of the Western Interior Basin contains a highly sampled latest Cretaceous dinosaur record (Dean et al. 2025: 1973-1974). However, even in a well-studied region, recorded fossil localities are not expected to be complete or unbiased. Fossil discovery depends on exposure, accessibility, previous fieldwork, and chance. Thus, known localities cannot be treated as a random sample of all possible fossil-bearing areas (Anemone et al. 2011: 169; Dean et al. 2025: 1974, 1979-1981).

Recent developments in open paleontological databases, geological data sources, geographic information systems, and machine learning methods make it possible to study this problem from a data science perspective. The Paleobiology Database (PBDB) provides fossil occurrence data with location and age information. These data can be accessed programmatically, which makes PBDB suitable for reproducible analytical workflows (Peters and McClennen 2016: 1-2; Uhen et al. 2013: 24). Macrostrat provides geological information on units, lithology, age, and map-based geological attributes (Peters et al. 2018: 1393-1395, 1400-1404). Together, these sources make it possible to connect fossil occurrence records with geological context at a spatial scale suitable for machine learning tasks.

This thesis therefore addresses dinosaur fossil potential mapping as a spatial machine learning problem. The central idea is to combine public fossil occurrence data from PBDB with geological information from Macrostrat to construct a reproducible grid-based modeling dataset for the Western United States. The model output is interpreted as a relative fossil potential or suitability score, not as a true probability that dinosaur fossils are present in a grid cell.

## 1.2 Fossil potential mapping as a spatial data-science problem

Fossil locality prediction and fossil potential mapping are not new ideas. Previous studies have used geospatial data, remote sensing, statistical models, and machine-learning methods to help identify areas where fossils are more likely to be found. Anemone et al. (2011: 169) used an artificial neural network trained on remotely sensed imagery to predict productive fossil localities in the Great Divide Basin of Wyoming. Wills et al. (2018: 186-187) developed predictive models for fossil-bearing localities in the Elliot Formation of South Africa, while Burk (2023: 1) applied weighted suitability analysis to the Cedar Mountain Formation in Utah. Block et al. (2016: 1-2) proposed a broader fossil potential framework that combined information about species distributions, fossil preservation, and fossil discovery. And Kaur et al. (2024: 1-2) used MaxEnt to model potential palaeontological sites in the Siwalik Hills, relying on presence and background information because true palaeontological absences were unavailable.

These studies show that fossil potential modeling can be approached in different ways. They also show that the task is strongly spatial, because fossil occurrences are linked to geographic locations, geological units, and the history of field discovery. However, previous studies differ in their taxonomic focus, study area, data sources, spatial scale, validation strategy, and reproducibility. Some are local or formation-specific, some rely on remote-sensing data, and others use expert-defined suitability scores or species-distribution modeling approaches. These differences do not reduce their value, but they show that fossil potential modeling can be done in different ways. The design depends on data availability, study scale, and interpretation goals.

The contribution of this thesis is not the invention of fossil potential modeling itself. Instead, this thesis applies and evaluates a reproducible spatial machine learning workflow based on open data. The workflow is used to map relative Mesozoic non-avian dinosaur fossil potential in the Western United States. It combines PBDB occurrence records with Macrostrat geological information, converts them into a grid-cell presence-background dataset, compares selected machine learning models, and evaluates them with a validation design that accounts for spatial structure. The resulting map is interpreted as a relative fossil potential map, not as a map of confirmed fossil presence.

From a data science perspective, the task can be seen as a spatial classification problem. The study area is divided into grid cells. Cells containing recorded target fossil occurrences are treated as positive examples, while cells without recorded target occurrences are handled as background examples. This follows the logic of presence-background modeling, where background samples describe available environmental conditions but do not imply true fossil absence (Kaur et al. 2024: 2; Wills et al. 2018: 191-192). Geological and spatial predictors are then used to model differences between cells with recorded target occurrences and background-candidate cells. This approach is useful because true fossil absences are generally not available in fossil potential modeling (Block et al. 2016: 2; Kaur et al. 2024: 2; Wills et al. 2018: 191). A cell without recorded dinosaur fossils may simply not have been sampled, may be covered, may lack exposed fossil-bearing rocks, or may not yet be represented in a database (Kaur et al. 2024: 3; Wills et al. 2018: 189, 191-192).

For this reason, the model output must be interpreted carefully. A high predicted score does not mean that a cell certainly contains dinosaur fossils. Instead, it means that the cell resembles grid cells with recorded non-avian dinosaur occurrences under the selected data sources, features, background definition, and model. This is why the final map should be understood as a relative fossil potential map rather than a map of confirmed fossil localities or true fossil presence probabilities (Block et al. 2016: 2; Burk 2023: 17-18; Kaur et al. 2024: 2-3).

## 1.3 Research aim and objectives

The aim of this thesis is to develop and evaluate a reproducible spatial machine-learning workflow for mapping relative non-avian dinosaur fossil potential in the Western United States. The workflow uses public fossil occurrence data from PBDB and public geological data from Macrostrat.

To achieve this aim, the thesis follows several steps. First, Mesozoic non-avian dinosaur occurrence records are downloaded from PBDB and checked for taxonomic and data-quality issues. Second, these records are converted into a grid-based presence-background dataset for the Western United States. Third, geological predictors are derived from Macrostrat, and spatial predictors are derived from the grid-cell coordinates. Features that are directly based on the target records are excluded to avoid target leakage. Fourth, selected machine-learning models are compared by using spatial validation. Fifth, one final model is selected to create a relative dinosaur fossil potential map. Finally, the results are interpreted, taking into account fossil record incompleteness, sampling bias, background selection, limits of spatial validation, and the use of public database sources.

## 1.4 Research questions

The thesis addresses the following research questions:

Research Question 1: How can PBDB occurrence records and Macrostrat geological data be integrated into a reproducible grid-based presence-background dataset for non-avian dinosaur fossil potential modeling?

Research Question 2: How well can selected spatial machine-learning models distinguish grid cells with recorded non-avian dinosaur occurrences from background-candidate cells under the chosen presence-background design?

Research Question 3: How should model performance be interpreted when validation accounts for spatial structure and in relation to the intended use and limitations of the fossil potential map?

Research Question 4: Which spatial and geological predictors are most important for the selected model’s fossil potential ranking in the held-out test region?

Research Question 5: Which areas are identified as relatively high-potential background regions, and how should these areas be interpreted given the limitations of the fossil record, data sources, and modeling approach?

These questions focus on relative fossil potential rather than true fossil presence. This distinction is necessary because fossil occurrence data usually show where fossils have been recorded, but not where fossils are truly absent. Cells without recorded fossils should therefore not be interpreted as fossil-free (Kaur et al. 2024: 2; Wills et al. 2018: 191). A model can evaluate whether certain cells resemble grid cells with recorded target fossil occurrences, but it cannot prove true fossil presence or absence.

## 1.5 Scope and limitations

The spatial scope of the thesis is limited to an area in the Western United States, shown in Figure 1. This region is useful because it combines scientific relevance, available data, manageable size, and clear interpretation. It includes several dinosaur-bearing regions with a comparatively rich public fossil record, including the Western Interior Basin and the Cedar Mountain Formation in Utah (Burk 2023: 4-5; Dean et al. 2025: 1973-1974). At the same time, focusing on the Western United States keeps the study area more manageable than a continental or global analysis.

<Figure 1: Full_study_area.png>

The taxonomic scope is limited to Mesozoic non-avian dinosaurs. This follows a common distinction in dinosaur paleontology. Studies such as Upchurch and Chiarenza (2024) and Dean et al. (2025) explicitly focus on non-avian dinosaurs when discussing the traditional Mesozoic dinosaur fossil record. Oschmann (2026: 352–353) uses the same distinction and explains that birds are part of Dinosauria, while dinosaurs are often separated into avian and non-avian dinosaurs. Excluding Aves therefore keeps the target group aligned with the intended study object and prevents bird records from being treated as positive examples. In PBDB queries, this can be implemented with Dinosauria^Aves when selecting results by taxonomy (Uhen et al. 2026: 9).

The temporal scope covers the Mesozoic Era, which lasted from approximately 252 to 66 million years ago. The Mesozoic is divided into the Triassic, Jurassic, and Cretaceous periods, with their time frames defined by the International Chronostratigraphic Chart v2026/06 (International Commission on Stratigraphy 2026).

The modeling unit is a regular 0.1° longitude-latitude grid cell. This grid structure provides a practical way to combine PBDB occurrence records with geological predictors derived from Macrostrat. But it also simplifies more complex geological and locality-level information. Individual cells may contain more than one geological unit or lithology, variation in surface exposure, and occurrence records with different levels of spatial precision (Peters et al. 2018: 1395-1401; Uhen et al. 2026: 35). Because the grid is defined in geographic coordinates, the cells have constant angular dimensions but are not equal in physical area, because meridians converge toward the poles (Kelly and Šavrič 2020: 1-2). The grid in this thesis is therefore a practical modeling simplification, but its implications are also considered as a limitation.

The model is set up as a presence-background classification task. A positive grid cell is a cell with at least one retained target occurrence. A background-candidate cell is a cell without a retained target occurrence under the selected data, filtering, and grid-assignment rules. This does not mean that background-candidate cells are true absences. This distinction is important because fossil occurrence databases show where fossils have been recorded, not where fossils have been searched for in every location. The final background strategy, predictor set, spatial validation design, class-imbalance handling, and interpretation workflow are described in Chapter 3.

The thesis also does not include field validation. The final fossil potential map may highlight areas that are similar to known fossil-bearing cells, but these areas should be interpreted as model-based candidates or relative suitability patterns. They should not be treated as confirmed fossil localities. Independent fieldwork, geological review from experts, and additional local data would be needed before the map could be used as evidence for actual fossil presence in specific locations.

Finally, the thesis is designed as a data science and spatial machine learning thesis. Paleontology and geology provide the context, but the main focus is the construction, evaluation, and interpretation of a reproducible modeling workflow. The thesis does not aim to develop a new paleontological theory, reconstruct true dinosaur distributions, or provide a complete geological assessment of all dinosaur-bearing formations in the Western United States.

## 1.6 Thesis Structure

After this introductory chapter, the thesis is structured as follows. Chapter 2 provides the background and related work. It introduces the fossil record as an incomplete and biased archive, explains why geological context is important for fossil potential modeling, and discusses sampling and discovery bias in dinosaur occurrence records. It then reviews previous work on fossil locality prediction and related geospatial modeling approaches. Finally, it introduces the methodological background for presence-background modeling, background selection, spatial validation, and evaluation under class imbalance.

Chapter 3 describes the data and methodology. It presents the study area, data sources, data acquisition, occurrence filtering, grid construction, geological feature engineering, background selection, candidate machine-learning models, validation design, and evaluation metrics. This chapter also explains how reproducibility is supported through fixed data snapshots, documented query parameters, and a structured coding workflow.

Chapter 4 presents the results. It describes the final modelling dataset, compares the candidate models, evaluates the selected workflow in the held-out test region, reports held-out predictor contributions. It also presents the final fossil potential map and identifies high-potential background candidate cells.

Chapter 5 discusses the results in relation to the research questions and previous work. It focuses on the interpretation of the fossil potential map, the role of selected predictors where relevant, the limitations of PBDB and Macrostrat data, the implications of presence-background modelling, and the limits of spatial validation.

Chapter 6 concludes the thesis by summarising the main methodological contribution, empirical findings, limitations, and possible directions for future research.

# 2 Background and related work

## 2.1 Fossil records, geological context, and dinosaur occurrence bias

### 2.1.1 The fossil record as an incomplete archive

The fossil record provides evidence of past life, but it is not a complete archive of all organisms that once lived. Only a small fraction of organisms become fossilized, and only a fraction of those fossils later become exposed, discovered, described, and recorded. This means that fossil occurrence data are shaped by many steps between the death of an organism and its later use in scientific research. These steps include biological traits, decay, transport, burial, chemical alteration, rock preservation, erosion, exposure, collecting activity, and taxonomic identification (Foote and Miller 2007: 1-2; Oschmann 2026: 17-18, 23-28). Finally, the fossil observation must be recorded in a database before it can become part of a dataset (Starrfelt and Liow 2016: 2).

A central issue is that the fossil record is incomplete, but still useful. Foote and Miller (2007) warn that two extremes should be avoided. On the one hand, the fossil record should not be treated as a perfect record of past life. On the other hand, it should not be dismissed as too biased to be useful. This distinction is important for this thesis. PBDB occurrence records are not seen as a complete record of all dinosaur fossils in the Western United States. However, they are also not described as unreliable. Instead, they are treated as a useful but biased sample of recorded fossil occurrences, whose limitations must be considered throughout the analysis (Foote and Miller 2007: 1-2).

One consequence of the incomplete fossil record is that absence from the record does not necessarily mean true absence. A taxon may be missing from the known fossil record of a place because it did not live there, but it may also be missing because its remains were not preserved, because suitable deposits were later eroded or covered, because the area has not been sampled, or because records have not entered a database. In other words, absence is only informative if the rocks were suitable for preserving that kind of fossil in general. Foote and Miller (2007: 2) emphasize this by arguing that absence has to be interpreted in its preservational context. They state that the absence of a particular taxon is more meaningful if the same rocks preserve other fossils with similar preservation requirements. If this geological context is missing, absence from the record remains difficult to interpret.

Therefore, this thesis uses a presence-background approach instead of a presence-absence approach. A grid cell with a recorded non-avian dinosaur occurrence is treated as a recorded presence. A grid cell without such a record is treated only as a background cell. This means that no target record is present in the selected dataset at the chosen spatial resolution, not that dinosaur fossils are truly absent. Using this approach helps to take the incompleteness of the fossil record into account.

### 2.1.2 Taphonomy, preservation, and geological controls

Taphonomy studies what happens to an organism from its death until it is discovered as a fossil (Oschmann 2026: 17). This includes processes such as decay, the breakup of the skeleton, transport, burial, and later diagenetic changes (Oschmann 2026: 18-28). Fossil preservation is the exception rather than the rule. Soft tissues usually decay quickly, while hard parts such as bones, teeth, and shells have a better chance of being preserved (Oschmann 2026: 17-22). However, even hard parts can be broken, transported, destroyed, dissolved, or otherwise altered after death, so fossils often preserve only part of the original organism and its original context (Oschmann 2026: 23-28).

Several taphonomic processes are relevant for interpreting fossil occurrence data. According to Oschmann (2026), organisms are often not preserved where they originally lived. Remains may be transported before burial, and terrestrial remains such as bones and teeth can become concentrated in places such as lakes or karst cavities. He distinguishes between living communities, death assemblages, and fossil assemblages. During the transition from a living community to a fossil assemblage, information can be lost through decay, disarticulation, damage, and transport after death (Oschmann 2026: 23-24). Second, preservation depends on biological and chemical conditions. Oxygen levels and microbial activity affect the decay of soft tissues, while mineral precipitation can sometimes help preserve them. After burial, diagenetic processes can further alter, deform, dissolve, or replace fossil material (Oschmann 2026: 18-20, 27-28).

Geological context is therefore essential for fossil potential modelling. Fossils are mainly found in sedimentary rocks, because sedimentary environments provide the conditions that are required for preservation. Foote and Miller (2007) describe that where fossils are found depends partly on where sedimentary rocks are preserved and exposed. They also mention a relationship between the amount of preserved sedimentary rock and the number of fossil species known from a given interval of geological time (Foote and Miller 2007: 1-2). Rock availability does not explain every pattern in the fossil record, but it limits what parts of past life can be observed.

This is especially important for dinosaur fossils. Non-avian dinosaurs were terrestrial vertebrates, and organisms that lived on land generally had a lower chance of fossilization than aquatic organisms. Land surfaces are often affected by erosion, whereas sediment accumulates more easily in environments such as rivers, lakes, and seas. Dinosaur remains therefore had a better chance of being preserved when they were buried quickly or transported into environments where sediment is being deposited (Foote and Miller 2007: 4). Oschmann (2026: 23-24) also describes that fossil assemblages can differ from the original living community because remains may be transported, mixed, disarticulated, and buried before fossilization. This is why the dinosaur fossil record not only reflects dinosaur biology, but also the environments in which remains were deposited, the later preservation of the rocks, and their present-day exposure.

However, suitable geology does not guarantee that dinosaur fossils will be recorded. A grid cell may contain Mesozoic sedimentary rocks but still have no recorded dinosaur fossils because of limited rock exposure, the local conditions were unsuitable for fossil preservation, or the area has not been sampled enough. Fossil occurrence data can also be influenced by where and how intensively paleontologists have collected. Geological information is therefore necessary for this thesis, but it is not enough to fully describe true fossil potential on its own.

### 2.1.3 Non-avian dinosaurs and the Mesozoic scope

The target group of this thesis is Mesozoic non-avian dinosaurs. This scope requires both a taxonomic and a temporal definition. Birds are part of Dinosauria, but paleontological studies often distinguish between avian and non-avian dinosaurs when referring to the traditional Mesozoic dinosaur fossil record. Oschmann (2026: 352-353) makes this distinction, while recent dinosaur studies by Upchurch and Chiarenza (2024) and Dean et al. (2025) also focus specifically on non-avian dinosaurs. In this thesis, the term "non-avian dinosaurs" is therefore used to exclude bird records from the target group.

The temporal scope is the Mesozoic Era, which is divided into the Triassic, Jurassic, and Cretaceous periods. The formal chronostratigraphic framework and boundary ages used in this thesis follow the International Chronostratigraphic Chart v2026/06 (International Commission on Stratigraphy 2026). This temporal scope is suitable because dinosaurs originated in the Late Triassic and non-avian dinosaurs became extinct in the Late Cretaceous, at the Cretaceous/Paleogene boundary (Dean et al. 2025: 1973; Oschmann 2026: 353; Upchurch and Chiarenza 2024: 2). The Mesozoic is therefore useful as a temporal filter for both fossil occurrence data and geological feature construction.

Dinosaur distributions changed throughout the Mesozoic. Their biogeographic history was shaped by changes in palaeogeography and climate, the fragmentation of Pangaea, changes in sea level and land connections, dispersal barriers and corridors, and regional extinctions. Not all dinosaur groups responded in the same way to these changes because of differences in their ecology and dispersal capacity (Upchurch and Chiarenza 2024: 1-5). Recorded fossil localities therefore reflect the distribution of organisms that lived under geographic and environmental conditions that differed substantially from those of the present day.

This biogeographic history provides important context, but reconstructing Mesozoic dinosaur distributions is not the aim of this thesis. Instead, the model examines the present-day spatial pattern of recorded dinosaur fossils in relation to geological conditions. This is a more realistic objective because these records reflect past dinosaur distributions, but they also depend on fossil preservation, rock exposure, sampling, and documentation. This means that the final map should be interpreted as a map of relative fossil potential based on the available fossil record and geological data. It is not a reconstruction of where dinosaurs lived during the Mesozoic.

### 2.1.4 Sampling and discovery bias in dinosaur occurrence data

Dinosaur occurrence data are affected by sampling and discovery bias. Fossil records can vary with outcrop accessibility, geographic location, sampling design, and academic or commercial interest, so some regions are more likely to be represented than others in fossil databases (Starrfelt and Liow 2016: 1-2). However, sampling bias is not determined by sampling intensity alone. Dean et al. (2025: 1977, 1979-1981) show that dinosaur detection can also be influenced by geological and surface conditions, including outcrop availability, present-day land cover, and the spatial arrangement of the available data. Sampling bias is therefore connected to both human research activity and the geological structure.

Starrfelt and Liow (2016) emphasize that the dinosaur fossil record is incomplete and affected by geological, physical, chemical, biological, and human factors. They treat fossil sampling as the combined process from fossilization, detection, and the final recording of an observation in a scientific database. Their analysis explicitly models this sampling process when estimating dinosaur richness (Starrfelt and Liow 2016: 1-2). Although their study focuses on temporal richness rather than spatial fossil potential mapping, the relevant point for this thesis is that observed dinosaur records reflect an incomplete and biased sampling process rather than a complete record of past dinosaurs.

Dean et al. (2025) provide a particularly relevant example from the latest Cretaceous dinosaur record of North America. They use occupancy modeling to distinguish estimated occupancy from detection probability and show that patterns in the raw fossil record can differ from modeled occupancy patterns. Geological outcrop and present-day land cover also affect dinosaur detection, according to their study (Dean et al. 2025: 1973, 1979-1981). This is directly relevant for a Western United States fossil potential model because it shows that even a comparatively well-sampled dinosaur record can be structured by geological and surface-detection conditions.

These studies show why a simple map of known fossil localities is not sufficient as a fossil potential map. Recorded occurrences reflect a combination of biological distribution, fossil preservation, rock exposure, and sampling. A region with many recorded occurrences may therefore have good preservation and exposure conditions, may have been sampled more extensively, or may combine several of these factors. This also means that few recorded occurrences do not necessarily indicate low fossil potential. The effects of these processes should be considered when interpreting the data and model results.

Sampling bias also affects how model predictors should be interpreted. Geological variables may describe conditions related to fossil preservation, but some may also be related to present-day fossil exposure and detection. This means that their contribution to a model should not automatically be interpreted as a purely biological or preservational effect. In this thesis, any sampling-related predictor must also be constructed without using the target dinosaur occurrences themselves. Otherwise, information derived from the target would be included in the predictor set and could make model performance appear stronger than it is. The final treatment of sampling-related variables is described in the feature-engineering and data-audit steps in Chapter 3.

### 2.1.5 Implications for fossil potential modeling

The issues discussed in this section have several implications for the modeling approach of this thesis. First, fossil occurrence data provide recorded presences, but not complete presence-absence information. This supports the presence-background design used in the thesis. Positive grid cells contain recorded non-avian dinosaur occurrences, while background grid cells contain no recorded target occurrence under the selected data and processing rules. Background cells therefore do not represent verified fossil absences (Wills et al. 2018: 191-192).

Second, geological context is important for both the definition of relevant areas and the interpretation of fossil potential. Rock age indicates whether geological units overlap the Mesozoic time interval. Lithology, depositional conditions, preservation history, and present-day exposure are relevant to fossil preservation and discovery (Foote and Miller 2007: 1-4; Block et al. 2016: 5). This supports the use of Macrostrat-derived geological predictors in the modeling dataset. Features related to Mesozoic age overlap identify geologically relevant cells, while lithology and sedimentary context describe geological conditions related to fossil preservation.

Third, fossil potential scores must be interpreted as relative and model-dependent. A machine-learning model trained on recorded occurrences and background cells can learn which cells are more similar to known occurrence cells. However, under this presence-background design, the model score should not be interpreted as the true probability that a fossil is present in a cell. Block et al. (2016: 2) also interpret presence-background model outputs as rankings of suitability rather than true probabilities of fossil occurrence. The final map should therefore be seen as a relative fossil potential surface based on the chosen features, background strategy, and validation design.

Finally, the limitations and spatial structure of the fossil record make validation design and transparent methodology important. Fossil occurrence records can be spatially clustered, together with the environmental conditions and collection effort associated with them (Wills et al. 2018: 193). The methodological background for presence-background modeling, background selection, and spatial validation is developed further in Section 2.3. The next section first reviews previous fossil locality prediction studies and positions this thesis within this context.

## 2.2 Fossil locality prediction and geospatial modeling

### 2.2.1 Fossil locality prediction as a geospatial problem

The use of spatial data for fossil discovery addresses a practical problem. Fossil localities can be difficult to find, and their discovery has traditionally depended on geological knowledge, field experience, extensive searching, and chance. Geospatial analysis can support this process by comparing known localities with geological, environmental, or remotely sensed information. Fossil locality prediction is therefore not a replacement for fieldwork, but a way to prioritize where field surveys should focus (Anemone et al. 2011: 169; Burk 2023: 1).

Anemone et al. (2011) provide an early example of this approach. Their study used remote sensing, geographic information systems, and an artificial neural network to predict productive mammalian fossil localities in the Great Divide Basin of Wyoming. The model was trained to recognize the spectral characteristics of known productive localities and other land-cover classes in Landsat imagery, and the resulting classifications were examined in a GIS environment (Anemone et al. 2011: 169-173). The study shows how fossil locality prediction can be formulated as a spatial classification task in which known localities provide training information and remotely sensed data provide spatial predictors.

At the same time, the study also shows an important aspect of fossil locality prediction: the model did not detect fossils directly. Instead, it identified surface characteristics that are associated with known fossil-bearing areas. In Anemone et al. (2011), the neural network classified pixels based on Landsat-derived spectral characteristics and land-cover classes. The resulting predictions were then further evaluated in GIS by applying terrain information to refine the candidate areas. The model therefore identified areas that were similar to known productive localities based on the available spatial data, rather than locations where fossils had been directly detected (Anemone et al. 2011: 171-175). This distinction is important for this thesis as well, because the final fossil potential map is also an indirect prediction based on spatial predictors and recorded fossil occurrences.

Geospatial prediction is only useful if the predictors capture conditions that matter for fossil discovery. Remote sensing can work well when fossil-bearing deposits have identifiable surface characteristics. However, remote sensing can become less effective when local surface conditions, such as vegetation cover, limited rock exposure, weathering, or erosion, make these characteristics difficult to detect. Burk (2023) found that Landsat data alone were not sufficient for the Cedar Mountain Formation model and that additional factors such as slope and aspect improved the suitability analysis. Kaur et al. (2024) likewise show that vegetation, topography, geomorphology, erosion, and other local conditions can affect fossil site prediction (Burk 2023: 17-18; Kaur et al. 2024: 2, 5-6). Fossil locality prediction is therefore context-dependent. A model may work well in one region or geological setting, but this does not mean that it will perform equally well in another region or setting.

### 2.2.2 Remote sensing, GIS, and suitability-based approaches

Several fossil locality prediction studies use remote sensing and GIS because these methods can describe present-day conditions that affect fossil exposure and discovery. Relevant conditions include the exposure of suitable rock units, vegetation and land cover, elevation, slope, aspect, and erosion. These variables do not detect fossils directly, but they can indicate whether potentially fossil-bearing rocks are exposed and accessible for exploration (Burk 2023: 1, 17-18; Wills et al. 2018: 189).

Burk (2023) applied this approach to the Early Cretaceous Cedar Mountain Formation in Utah. This study is especially relevant because it focuses on a dinosaur-bearing formation in the Western United States. Burk used spectral information from Landsat 8 and known fossil localities in a weighted suitability analysis. An initial version of the model was field tested, and the resulting observations were used to revise the analysis. Slope and aspect were later used to further refine predicted fossil locality potential (Burk 2023: 7-17). The final refined model was compared with known fossil localities, but was not field tested for accuracy (Burk 2023: 17).

Burk's study is relevant to this thesis because it combines a dinosaur-bearing rock formation with present-day surface and terrain information. The geological map shows where the relevant rock formation is exposed, while remotely sensed and topographic variables describe the conditions at the surface. The study therefore shows that fossil locality potential can depend on several types of spatial information.

At the same time, Burk's weighted suitability approach differs from the workflow of this thesis. Burk (2023) focused on a specific geological formation and relied on detailed locality information, local geological data, and field observations to refine the model. In contrast, the study area of this thesis is a much broader region across the Western United States. The thesis also uses public fossil occurrence data from PBDB and geological information from Macrostrat. For this reason, the workflow cannot rely on the same level of local field knowledge or formation-specific adjustments. However, even though local geological detail and direct field validation are more limited, the advantage of this thesis is broader geographic coverage and a more reproducible database-based workflow.

### 2.2.3 Presence-only, presence-background, and fossil site modeling

A central challenge in fossil locality modeling is the lack of reliable absence data. Known fossil localities can be mapped, but a location without a fossil record cannot automatically be treated as a true absence. Incomplete sampling makes it difficult to distinguish between places where fossils are genuinely absent and places where they have simply not been recorded (Wills et al. 2018: 191–192; Kaur et al. 2024: 2–3). For this reason, fossil prediction studies may use presence data together with background data instead of confirmed absences. 

Wills et al. (2018) addressed this problem in a study of fossil-bearing localities in the Elliot Formation of South Africa. They used known fossil bone-bearing localities and present-day environmental variables to model areas that are suitable for fossil discovery. Their choice of modeling approach was constrained because the locality database contained fossil presences but no confirmed fossil absences (Wills et al. 2018: 189, 191-192). This is directly relevant to this thesis because the PBDB data used here also provide information about recorded fossil occurrences, but not about confirmed fossil absences.

Wills et al. (2018) also show how grid cells can be used in fossil locality modeling. They created 250 × 250 m cells across the Elliot Formation and linked these cells to environmental data and known fossil localities (Wills et al. 2018: 192-193). This is similar to the grid-based structure used in this thesis, although the spatial scale, study area, data sources, and predictors are different. Wills et al. also note that the lack of true absence data can lead to overprediction of positive sites and suggest further field testing and more detailed remote sensing as possible improvements (Wills et al. 2018: 196).

Kaur et al. (2024) provide a more recent example using MaxEnt to predict palaeontological sites in the Siwalik Hills near Chandigarh, India. MaxEnt is mainly used for species distribution modeling, but Kaur et al. applied the same general approach to fossil site prediction. Their model combined georeferenced fossil localities with environmental layers to estimate suitability for discovering fossil locations on the present-day landscape. Because palaeontological absences were not available, they used presence data together with background data (Kaur et al. 2024: 2-3).

Kaur et al. (2024) also show why the choice of background data matters. They describe background data as a sample of the environmental conditions available around known fossil localities. They also emphasize that fossil presence records can be spatially biased because collection effort may be different across regions, which affects where fossil records are available (Kaur et al. 2024: 2-3). This is again relevant to this thesis, in which background cells provide comparison locations but are not treated as true fossil absences.

The results of Kaur et al. (2024) also show the limits of this type of model. Their field surveys found that fossil discovery showed a degree of randomness and that fossil density did not directly follow the predicted values. The authors suggest that depositional environment, sediment type, geomorphology, and erosion may explain part of this difference because these factors were not fully included in the model (Kaur et al. 2024: 5). Fossil potential maps can therefore help identify patterns and possible search areas, but they do not guarantee that fossils can be found at a certain location.

### 2.2.4 Components of fossil potential

While some studies focus mainly on remote sensing or local suitability variables, other approaches divide fossil potential into several components. Block et al. (2016) proposed a continental-scale approach for Australian megafauna that separated fossil potential into three components: past suitability for the species to occur, geological suitability for fossil preservation, and present-day suitability for fossil discovery. Their study found that combining the climate-envelope, preservation, and discovery models produced the most accurate predictions of potential fossil sites at the continental scale (Block et al. 2016: 1-2).

The main value of this approach is that it treats biological occurrence, fossil preservation, and fossil discovery as separate parts of fossil potential. In the Block et al. (2016) study, an area must have provided suitable living conditions for the taxon at that time, suitable conditions for fossil preservation, and present-day conditions that allow fossils to be discovered. Each component is modeled separately before the results are combined (Block et al. 2016: 1–2).

This thesis does not model these three components separately. It does not reconstruct palaeoclimate-based dinosaur distributions or build a separate model of present-day fossil discovery. Instead, it uses recorded PBDB occurrences together with geological predictors. These occurrence records are the result of several stages, including fossilization, discovery, and recording in a scientific database. Dinosaur detection can also depend on geological outcrop and present-day surface conditions (Dean et al. 2025: 1973, 1977; Starrfelt and Liow 2016: 1-2). This means that the model in this thesis learns patterns in the recorded fossil data rather than reconstructing the past distribution of non-avian dinosaurs.

The dinosaur-specific studies discussed in Section 2.1 provide additional support for this interpretation. Starrfelt and Liow (2016) show that the observed dinosaur fossil record is affected by sampling bias, while Dean et al. (2025) show that dinosaur detection in North America is influenced by factors such as geological outcrop and present-day land cover. These studies do not predict fossil localities, but they help explain why recorded dinosaur occurrences should not be interpreted as a direct representation of past dinosaur distribution (Dean et al. 2025: 1973-1974, 1977, 1979-1981; Starrfelt and Liow 2016: 1-4).

### 2.2.5 Positioning of the thesis

The reviewed studies show that fossil locality prediction can be approached in different ways. The discussed approaches use remote sensing, suitability analysis, presence-background methods, or combinations of biological, preservation, and discovery models. Their workflows also differ in study area, data sources, spatial scale, validation, and taxonomic focus. There is therefore no single standard approach to fossil locality modeling.

This thesis builds on these approaches but differs in its study area, data sources, and modeling design. It focuses on Mesozoic non-avian dinosaur fossil potential across the Western United States and combines public fossil occurrence data from PBDB with geological data from Macrostrat. The study area is divided into regular grid cells, and the modeling task uses a presence-background design. Different machine-learning models are compared using spatial validation, and the final map is interpreted as a relative fossil potential surface.

This design has several advantages. Using public data sources supports reproducibility, while grid cells provide consistent spatial units for combining fossil occurrences and geological information. Comparing several machine-learning models also allows the thesis to test whether different model types produce similar or different results. Spatial validation is important because nearby observations may not be independent. If spatially similar observations occur in both the training and test data, random data splits can make model performance appear better than it really is (Roberts et al. 2017: 914, 917–918).

However, the broader regional scale also limits how much local geological detail can be represented. The model cannot replace formation-level knowledge or direct field validation. It also does not separate past dinosaur distribution, fossil preservation, exposure, discovery, and database recording into independent model components. These limitations are not weaknesses of this thesis alone. Instead, they are general challenges of fossil potential modeling with incomplete occurrence data. The aim is therefore to make the main assumptions clear and evaluate a transparent spatial machine-learning workflow under these conditions.

This leads to the methodological foundations discussed in the next section. Section 2.3 explains the methodological basis for the presence-background design, background selection, spatial validation, and model evaluation.

## 2.3 Presence-background modeling, background selection, and spatial model evaluation

### 2.3.1 Presence-background modeling

The modeling task in this thesis uses presence-background data rather than presence-absence data. Presence-absence data contain locations classified as presences or absences. In contrast, presence-background data contain known presence locations and additional background locations whose true presence or absence status is unknown (Wang and Stone 2019: 73-74). In this thesis, positive grid cells contain recorded non-avian dinosaur occurrences. Background cells contain no recorded target occurrence, but they are not confirmed fossil absences.

This distinction is important for fossil potential modeling. PBDB provides records of fossils that have been discovered and documented, but it does not provide systematic presence-absence information for every grid cell. A cell without a recorded non-avian dinosaur occurrence may truly contain no target fossils, but it may also contain fossils that have not been discovered or recorded. Treating all such cells as confirmed absences would therefore be misleading. This supports the use of a presence-background design (Kaur et al. 2024: 2-3; Wills et al. 2018: 191-192).

Presence-background methods are widely used in species distribution modeling when reliable absence data are not available. Wang and Stone (2019) show that the methods they examine can estimate relative probability or intensity of presence from presence-background data. Estimating absolute probability generally requires additional information or assumptions, such as knowledge of prevalence (Wang and Stone 2019: 73-78).

This distinction affects the interpretation of the models in this thesis. The models are trained to distinguish grid cells with recorded target occurrences from selected background cells based on the chosen predictors. They are not interpreted as estimating the true probability that a dinosaur fossil occurs in a cell. Phillips et al. (2009: 185-186) also explain that a model trained with presence-background data distinguishes recorded presence locations from background locations, rather than true presences from true absences. The output of this thesis is therefore a relative fossil potential score based on the selected predictors, background strategy, and spatial resolution.

### 2.3.2 Background selection and pseudo-absence strategy

Because background cells are not true absences, their selection is an important modeling decision. Which background cells are actually used in the modeling task determines which cells the recorded occurrence cells are compared with. A background drawn from the entire study area creates a different modeling problem from a background restricted to geologically relevant areas. The choice therefore affects both what the model learns and how its predictions should be interpreted.

Background selection is related to the use of pseudo-absences in species distribution modeling, but the two terms are not identical. Pseudo-absences are artificial absence-like observations used when reliable absences are unavailable. Background locations do not imply that the target is absent. Instead, they represent comparison locations whose true status may be unknown (Phillips et al. 2009: 182; Wisz and Guisan 2009: 1-2).

Barbet-Massin et al. (2012) further show that pseudo-absence design can interact with the modeling method. In their simulation, GLM and GAM performed well with large numbers of pseudo-absences, while classification trees, boosted regression trees, and Random Forest performed best when the number of pseudo-absences was closer to the number of presences. Repeated pseudo-absence sampling could also reduce variation when smaller samples were used (Barbet-Massin et al. 2012: 327-328, 331-332). This is relevant to the thesis because different model families are compared using the same dataset. A background design that is optimal for one model may not be optimal for another. At the same time, changing the background cells for every model would also change the comparison data. The final strategy should therefore be applied consistently.

Fossil potential modeling adds a geological aspect to background selection. If background cells are sampled from all non-positive cells, the sample may include areas without geologically relevant Mesozoic rocks. Such cells may be very different from the recorded occurrence cells and can make the comparison less focused on the geological conditions that matter for fossil potential. A geologically restricted background would instead limit the comparison to cells that are more plausible candidates for Mesozoic dinosaur fossils. However, this restriction is not automatically better because it depends on the modeling goal and on which geological information is already included in the features. The selected background strategy and its implementation are explained in Chapter 3.

### 2.3.3 Sampling bias and target-group background

Background selection is also affected by sampling bias. Presence records provide information not only about the fossil occurrence pattern, but also about where observations have been collected and stored in a database. If occurrence records are spatially biased while background locations are sampled differently, the model may partly learn patterns of sampling effort rather than the differences in geological suitability (Phillips et al. 2009: 181-183).

One approach for reducing this problem is target-group background. Instead of sampling background locations randomly across the study area, records from a broader group of taxa are used to represent where sampling has taken place. This approach assumes that the broader group was collected or observed in similar ways to the target species. Phillips et al. (2009) found that target-group background improved model performance across the methods they tested, especially when sampling bias was strong (Phillips et al. 2009: 182-183, 190-193).

Barber et al. (2022) provide a more recent evaluation of target-group background using MaxEnt. The uncorrected models in their study often reflected sampling effort more than underlying habitat suitability. This bias was reduced by using a background based on records from a broader group of taxa. However, the method sometimes overcorrected in poorly sampled areas. For this reason, the authors emphasize that the target group must be chosen carefully and should reflect similar sampling processes (Barber et al. 2022: 128-131, 138-139).

Target-group background is therefore a possible way to address sampling bias, but its use requires assumptions about whether the broader group reflects the same sampling process as the target records. For fossil data, these assumptions may be difficult to justify because different fossil groups can be collected, identified, and recorded under different conditions. The background strategy used in this thesis is explained in Chapter 3.

### 2.3.4 Spatial autocorrelation and spatial validation

Spatial fossil potential modeling must also address spatial structure in the data. Nearby grid cells may share similar characteristics, such as geology, depositional history, exposure conditions, land cover, and sampling history. As a result, observations close to each other are often more similar than observations farther apart. This spatial autocorrelation can create problems for model evaluation because random train-test splits may place very similar nearby cells in both the training and test sets (Roberts et al. 2017: 913-914; Valavi et al. 2019: 225-226).

Roberts et al. (2017) discuss why this is a problem for model evaluation. If nearby and spatially related observations occur in both the training and test data, the test data are not fully independent from the training data. Internal dependencies can then lead to underestimation of predictive error. As a result, random cross-validation can make model performance appear better than it would be when predicting to spatially separated areas (Roberts et al. 2017: 914-917).

Spatial blocking is one way to reduce this problem. Instead of randomly assigning nearby observations to different folds, spatial blocking keeps geographically separated groups of observations in different training and validation folds. This provides a stronger test of how well the model transfers across space (Roberts et al. 2017: 915, 917). However, spatial blocking also needs to be designed carefully. If different regions contain different predictor conditions, holding out an entire region may force the model to predict on the test data under conditions that are poorly represented in the training data. The resulting evaluation can then test both spatial transfer and extrapolation at the same time (Roberts et al. 2017: 915, 917).

Valavi et al. (2019) provide a practical framework for creating spatially or environmentally separated validation folds. Their blockCV approach includes spatial blocks, spatial buffers, and environmental blocks and can also be used with presence-background data (Valavi et al. 2019: 226-229). These approaches show that the validation design should be chosen according to the spatial structure of the data and the intended prediction task.

Spatial validation is relevant for this thesis because the final model is applied across a large part of the Western United States. Random splits would not be appropriate because they can place nearby cells in both the training and test data. Instead, the evaluation should examine how well the model performs when training and test observations are spatially separated. The spatial test region and cross-validation design used in this thesis are explained in more detail in Chapter 3.

### 2.3.5 Limits of spatial validation and map accuracy interpretation

Although spatial validation is important, it should not be confused with independent map accuracy evaluation. Wadoux et al. (2021) argue that spatial cross-validation should not be used to assess overall map accuracy. They explain that both standard and spatial cross-validation can produce biased estimates of map accuracy, while probability sampling combined with design-based inference can provide unbiased map-accuracy estimates (Wadoux et al. 2021: 2-5).

This distinction is important for the thesis. Spatial validation is used here to evaluate how well the model performs when training and test observations are spatially separated. It does not provide an unbiased estimate of the accuracy of the final fossil potential map. A separate assessment of map accuracy would require a validation sample that was collected using a probability sampling design. This thesis does not include such independent field validation.

Model evaluation and map interpretation should therefore remain separate. Spatial cross-validation and a spatial test region evaluate model performance under the selected data and validation design. The selected model is then applied to the entire study grid to create the final fossil potential map. The map should therefore be interpreted as a relative fossil potential prediction, not as an independently validated map of actual fossil localities.

This distinction also affects the interpretation of high-scoring background cells. A high score means that a background cell has characteristics that the model associates with recorded occurrence cells. It does not show that fossils are actually present in that cell. High-scoring background cells can therefore be interpreted as possible high-potential areas for further investigation, but not as confirmed fossil localities.

### 2.3.6 Model evaluation under class imbalance

The modeling data in this thesis contain fewer recorded positive cells than background cells. This class imbalance affects how model performance should be evaluated. Accuracy can be misleading in an imbalanced dataset because a model may correctly classify many observations from the larger background class while performing poorly on the smaller positive class. For calculating the classification metrics, recorded positive cells are treated as the positive class and background cells as the negative class, although background cells are not confirmed fossil absences. The overall accuracy could still be high because it is defined as follows:

$$\mathrm{Accuracy} = \frac{\mathrm{True\ Positives} + \mathrm{True\ Negatives}}{\mathrm{Total}}$$

Even if the model performs poorly on the smaller positive class, correct classifications in the much larger background class could still result in a high overall accuracy score. Saito and Rehmsmeier (2015) demonstrate this with an example in which accuracy remains unchanged between a balanced and an imbalanced dataset, while precision and several other metrics show a clear decline in performance (Saito and Rehmsmeier 2015: 5-7).

Precision-recall evaluation is useful when the positive class is relatively small. Precision measures the share of observations classified as positive that belong to the positive class, while recall measures the share of positive observations that are identified:

$$\mathrm{Precision} = \frac{\mathrm{True\ Positives}}{\mathrm{True\ Positives} + \mathrm{False\ Positives}}$$
$$\mathrm{Recall} = \frac{\mathrm{True\ Positives}}{\mathrm{True\ Positives} + \mathrm{False\ Negatives}}$$

Saito and Rehmsmeier (2015) show that precision-recall evaluation can reveal performance differences that may be less visible in accuracy or ROC-based evaluation when datasets are imbalanced (Saito and Rehmsmeier 2015: 5-7, 12-14). But in this thesis, these measures refer to positive and background labels. Precision therefore measures the share of predicted positive cells that are recorded positive cells, not the share that truly contain fossils. Average precision summarizes performance across different points of the precision-recall curve and is calculated as:

$$\text{Average Precision} = \sum_n (R_n - R_{n-1})P_n$$

where Pn and Rn represent precision and recall at the n-th threshold. 

Davis and Goadrich (2006) show that ROC and precision-recall curves are mathematically related, but they emphasize that precision-recall curves can provide a clearer view of model performance when the classes are highly imbalanced. In such cases, differences in false-positive predictions may appear small in ROC space because the number of negative observations is large. They also show that a model with a higher ROC-AUC does not necessarily have a higher area under the precision-recall curve (Davis and Goadrich 2006: 1-6).

$$\text{True Positive Rate} = \frac{TP}{TP + FN}$$
$$\text{False Positive Rate} = \frac{FP}{FP + TN}$$
$$\text{ROC-AUC} = \int_0^1 \text{TPR}(\text{FPR})\text{ }d(\text{FPR})$$

The interpretation of precision-recall performance also depends on the proportion of positive and background classes in the data. Precision-recall results should therefore be interpreted within the selected background and validation design rather than compared directly across differently constructed datasets (Saito and Rehmsmeier 2015: 7).

For this thesis, this supports the use of average precision as the main comparison metric, together with precision-recall evaluation. ROC-AUC is used as a secondary metric. The metrics are interpreted as distinguishing recorded positive and background cells, not confirmed fossil presences and confirmed fossil absences. 

### 2.3.7 Machine learning model families

The thesis compares a small set of machine-learning model families rather than a large collection of algorithms. This is an intentional choice. The main methodological challenge is not to test as many models as possible, but to construct a reproducible dataset, define an appropriate background strategy, apply spatial validation, and interpret the results cautiously. A limited model set keeps the comparison focused and easier to interpret.

Logistic Regression serves as a simple baseline model. It is a standard method for binary classification, and multiple logistic regression can use several predictor variables to estimate the probability of one of two classes (Ault et al. 2025: 274-275, 304). In species distribution modeling, logistic regression is also used when presence data are combined with absence or pseudo-absence data (Wisz and Guisan 2009: 2). For this thesis, Logistic Regression provides a comparison for the more flexible tree-based models. Because the response classes in this thesis are recorded positive and background cells, its output is not interpreted as the true probability of fossil occurrence. If the tree-based models perform clearly better, this suggests that they capture predictive patterns that the logistic model does not. If performance is similar, the simpler model may already capture much of the pattern.

Random Forest is included as a tree-based ensemble method. Breiman (2001: 5-6) defines Random Forests as collections of randomized tree-structured classifiers whose predictions are combined through voting. For this thesis, Random Forest provides a more flexible comparison point than Logistic Regression. Breiman (2001: 23-24) also describes feature importance measures that evaluate how model performance changes when information from individual predictors is disrupted. This feature importance describes the fitted model and should not be interpreted as evidence of a causal relationship.

Gradient boosting is included as a second tree-based ensemble approach. Friedman (2001) describes gradient boosting as a method that builds an additive model step by step. In tree-based gradient boosting, new trees are added sequentially to improve the current model according to a selected loss function (Friedman 2001: 1189-1195). This differs from Random Forest, which combines many randomized trees rather than building the ensemble sequentially. Gradient boosting also requires choices about parameters such as the number of iterations, learning rate, and tree size. These parameters can affect model performance and should therefore be selected carefully (Friedman 2001: 1203-1206, 1215-1216).

The final implementation details, including the exact estimators, preprocessing, class-imbalance handling, hyperparameter search spaces, and interpretation tools, are described in Chapter 3. In Chapter 2, the purpose is only to justify why these model families are appropriate candidates for the modeling problem.

### 2.3.8 Implications for this thesis

The methodological background described in this section leads to several decisions for the thesis. First, the dataset is treated as presence-background data, not presence-absence data. This means that the model compares recorded occurrence cells with selected background cells, and all predictions must be interpreted in relative terms.

Second, background selection is an important modeling decision. The background sample defines which cells are used for comparison with the positive class and affects both model performance and map interpretation. For this reason, the final background strategy is explained in Chapter 3 and is treated as a modeling decision that requires careful consideration.

Third, biases in the fossil record must be considered. Recorded dinosaur occurrences reflect not only the underlying fossil distribution, but also preservation, exposure, collection, and database recording. Sampling-context variables must therefore be constructed without target leakage.

Fourth, spatial validation is necessary because random splitting can produce overly optimistic results when nearby cells are similar. However, spatial validation does not provide an independent evaluation of overall map accuracy. The final map remains a relative fossil potential map, not a field-validated fossil occurrence map.

Fifth, model evaluation should use metrics that match the data structure and research goal. Because the modeling data contain fewer recorded positive cells than background cells, average precision is used as the main comparison metric together with precision-recall evaluation. ROC-AUC is used as a secondary metric, while accuracy is not used as a main evaluation metric. These metrics distinguish recorded positive cells from background cells.

These methodological choices provide the transition from the literature review to the practical workflow in Chapter 3. The next chapter describes how the study area, data sources, grid construction, occurrence filtering, feature engineering, background selection, model comparison, and validation design are implemented in this thesis.

# 3 Methodology

This chapter describes the data and methods used to build and evaluate the fossil potential modeling workflow. The workflow combines public fossil occurrence and geological data in a grid-based spatial machine learning approach. The chapter first defines the study area and spatial framework, followed by the data sources and dataset construction. The later sections describe the modeling approach, validation design, evaluation metrics, and final mapping workflow.

The implementation was organized into reproducible workflow steps. The first notebook, 01_dataset_construction_and_eda.ipynb, covers the PBDB audit, grid-based target-label construction, Macrostrat parsing, initial feature construction, exploratory checks, and construction of the initial modeling dataset. The later notebooks cover modeling, validation, and mapping and are described in the corresponding sections of this chapter.

## 3.1 Study area and spatial grid

The thesis uses a grid-based spatial modeling design. The study area is divided into regular grid cells, with each cell representing one observation in the modeling dataset. Fossil occurrence records from PBDB are assigned to these cells, while Macrostrat-derived geological information is linked to them through centroid queries. This creates a common structure for combining paleontological and geological data.

This design is a practical simplification. Fossil occurrences are point or locality-based records, while geological information varies spatially and may include several mapped units within one grid cell. A grid-based approach cannot represent every local geological or taphonomic detail, but it provides a consistent spatial structure for data integration, analysis, modeling, validation, and mapping. Grid-based approaches have also been used in previous fossil locality modeling studies, but the spatial resolution depends on the study design and scale (Wills et al. 2018: 188, 193).

### 3.1.1 Study area

The spatial scope of the thesis is the Western United States. This study area is represented by the bounding box [-125, -102, 33, 49], corresponding to longitude limits from -125° to -102° and latitude limits from 33° to 49°. The same bounding box was used for the PBDB occurrence query, grid construction, and Macrostrat centroid queries. 

The Western United States was selected because it contains important dinosaur-bearing regions while remaining manageable for a reproducible master’s thesis workflow. The study area includes parts of the Western Interior Basin and formations such as the Cedar Mountain Formation in Utah (Burk 2023: 4-5; Dean et al. 2025: 1973-1974). Compared with a continental or global study area, the selected region also limits the number of grid cells and geological queries required by the workflow.

The study area is not intended to represent all dinosaur-bearing regions of North America. Instead, it defines the spatial extent in which the workflow is developed and evaluated. Predictions outside the bounding box are not part of the thesis, and the results only apply to this area.

### 3.1.2 Grid design

The entire grid is made up of regular 0.1° × 0.1° longitude-latitude grid cells. The grid was constructed in geographic coordinates using the coordinate reference system EPSG:4326. With the selected bounding box and resolution, it contains 230 columns, 160 rows, and 36,800 cells. Each cell has a unique `cell_id`, and the grid is ordered from south to north by rows and from west to east by columns. 

The grid was created specifically for this thesis and saved as `grid_cells.parquet` in the interim data directory `data/interim`. The same grid is used throughout the workflow. PBDB occurrences are assigned to grid cells, Macrostrat is queried at cell centroids, target labels are defined at grid-cell level, and the initial modeling dataset contains one row per cell.

The 0.1° resolution was chosen as a compromise between spatial detail and computational feasibility. A finer grid would increase the number of cells and Macrostrat queries. It could also make the modeling workflow more sensitive to coordinate uncertainty in the fossil occurrence records. A coarser grid would reduce computational cost but would also combine more spatial and geological variation into each cell. The chosen grid resolution is therefore a useful intermediate scale.

Because the grid is defined in geographic coordinates, all cells have the same angular dimensions but not the same physical area. The physical width of a longitude degree decreases with latitude as meridians converge toward the poles. As a result, all cells within one grid row have the same physical area, while cell area decreases toward the north. This limitation is considered when interpreting the results later in this thesis. 

The grid boundary rule was defined so that the study area boundary is included. Points on internal boundaries are consistently assigned to the cell to the east or north, while points on the maximum longitude or latitude boundary are assigned to the final column or row. This avoids unclear assignments for occurrences located exactly on grid boundaries.

The grid forms the basis of the later presence-background dataset. A cell is labeled as positive if it contains at least one retained target PBDB occurrence after the audit and grid assignment described in Sections 3.3.1 and 3.3.2. Cells without retained target records are background-candidate cells, not confirmed absences.

## 3.2 Data sources

This thesis uses two main public data sources. The Paleobiology Database (PBDB) was queried for fossil occurrence records, and Macrostrat was queried for geological information at the grid-cell centroids. PBDB provides the records used to construct the target labels, while Macrostrat provides geological data used to construct geological predictor candidates. Both sources were accessed through public APIs, and the downloaded source data and query metadata were saved before later processing.

Using public data sources supports reproducibility. However, both databases are updated over time, so their current contents may differ from the data used in this thesis. This thesis is based on a specific data snapshot, and the corresponding query parameters, request URLs, retrieval dates, and source files were saved as part of the workflow. The PBDB and Macrostrat data used in this thesis were retrieved on 8 July 2026.

### 3.2.1 Paleobiology Database

The Paleobiology Database is an online public resource for paleontological data. It provides fossil occurrence records together with taxonomic, geographic, geological, collection, and bibliographic information. The database is maintained by a broad international paleontological research community (Uhen et al. 2026: 1-2).

PBDB is used in this thesis as the source of recorded fossil occurrences for target-label construction. It is not used as evidence of true fossil absence. Cells without retained target records are later treated as background-candidate cells, as described in Section 3.3.2.

The PBDB data were downloaded through the PBDB occurrence-list API endpoint. The API uses URL-based requests with parameters that define the requested taxonomy, time interval, geographic extent, and output fields, and it can return machine-readable data such as JSON (Peters and McClennen 2016: 4-5). For this thesis, the version 1.2 endpoint `occs/list.json` was used, which returns information about one or more occurrences (PBDB Data Service, n.d.).

The raw PBDB query was designed to target Mesozoic non-avian dinosaur records in the Western United States. The query used `base_name=Dinosauria^Aves`, the named interval `Mesozoic`, `timerule=major`, the study area bounding box, and `cc=US`. Additional output fields were requested for coordinates, taxonomy, identification, locality, time, stratigraphy, lithology, environment, references, and collection information. The exact query parameters are stored in the implementation metadata.

The PBDB User Guide recommends reporting the date and parameters of a PBDB download because the database is updated over time (Uhen et al. 2026: 4). The downloaded occurrence records were therefore saved together with the query metadata in a JSON snapshot, which serves as the reference source file for the workflow. A Parquet copy of the occurrence table was also saved for convenient analysis.

Although the query was designed to target non-avian dinosaurs, the returned data still required further checks before target-label construction. PBDB occurrences can contain uncertain identifications and taxonomic information that may change as taxonomic opinions are updated (Uhen et al. 2026: 3, 9, 42). Trace fossils and form taxa also required checking against the intended target definition of non-avian dinosaurs. The records were therefore audited before target-label construction, as described in Section 3.3.1.

### 3.2.2 Macrostrat

Macrostrat is a geological data platform that combines information about rock units, geological ages, lithology, stratigraphic names, and geological maps. It links geological information to spatial and temporal data and provides access through a public API (Peters et al. 2018: 1393, 1395-1396, 1404).

Macrostrat was used because it provides standardized geological information that can be transformed into grid-level predictor candidates. Macrostrat does not provide fossil potential variables. Instead, the geological attributes are processed to build dataset features which are then used in the workflow.

The central Macrostrat element used in this thesis is the geological unit. Macrostrat units represent rock or sediment bodies that are distinguished by genetic, lithological, chronological, or stratigraphic properties. Units can include information such as lithology, age estimates, stratigraphic names, and spatial context (Peters et al. 2018: 1395). These properties make Macrostrat useful for deriving broad geological features such as whether a grid-cell centroid intersects a unit with Mesozoic age overlap or sedimentary lithology.

The Macrostrat API was queried at the centroid of each grid cell. The endpoint was `https://macrostrat.org/api/v2/geologic_units/map`, using `scale=medium` and `format=json`. This query returns geological map-unit information for a latitude-longitude coordinate (Peters et al. 2018: 1404).

The raw query results were stored in a JSONL file before parsing and feature construction. All 36,800 grid-cell centroids were queried. Macrostrat returned geological records for 33,536 cells, while 3,264 cells returned no records. Cells without returned records remained part of the complete grid and were handled later when the eligible modeling sample was defined.

Macrostrat provides standardized geological information from existing maps and other source data rather than field observations collected specifically for each grid cell (Peters et al. 2018: 1394, 1400). It is therefore used in this thesis as a reproducible source of broad geological context rather than as a complete representation of local geology.

The transformation of the returned Macrostrat information into age- and lithology-based predictor candidates is described in Section 3.3.3.

## 3.3 Dataset construction

This section describes how the PBDB and Macrostrat source data were transformed into the initial grid-level modeling dataset in Notebook 01. The process includes the PBDB audit and target-label construction, Macrostrat parsing and geological feature construction, and the combination of both data sources into one table with one row per grid cell.

The output of this step is not the final training dataset. The background strategy, final predictor set, preprocessing, and validation design are defined later in Notebook 02. More detailed Macrostrat descriptors are retained in a separate intermediate table.

### 3.3.1 PBDB target definition and audits

The raw PBDB snapshot contained 5,053 occurrence records. Initial checks confirmed that all records had unique PBDB occurrence identifiers, that the coordinates were valid numeric values, and that all records were located within the study area bounding box. No duplicate occurrence identifiers or records outside the study area were found.

Although the PBDB query was designed to target Mesozoic non-avian dinosaurs, the returned records required further review before target-label construction. Three audit steps were considered: avian-related records, ichnotaxa or form taxa, and records with taxonomic uncertainty or broad taxonomic resolution.

The first audit checked for avian-related records because the taxonomic scope of this thesis is non-avian dinosaurs. A predefined list of avian or Mesozoic bird-related terms was used, which includes `Aves`, `Avialae`, `Ornithurae`, `Ornithuromorpha`, `Enantiornithes`, `Avisauridae`, `Hesperornithiformes`, `Hesperornithes`, `Hesperornithidae`, `Ichthyornithes`, and `Brodavidae` (Wu et al. 2025: 1-2; O’Connor 2022: R1166-R1168; Bell and Chiappe 2022: 1-2, 10; Clarke 2004: 5-7; Atterholt et al. 2018: 1-2, 5; Martin et al. 2012: 59-60). This list is based on a broad literature review as a practical screening step and is not intended to be a complete list of Mesozoic birds. 

These terms were searched in the identified name, accepted name, primary name, class, order, family, and genus fields. Matching was based on complete taxonomic terms rather than substrings. This prevented terms such as `Aves` from matching unrelated longer names. The audit identified 21 avian-related records, which were marked for exclusion from the primary target set.

The second audit step identified ichnotaxa and form taxa. Ichnotaxa are taxonomic names applied to trace fossils, such as tracks or other biological traces. Form taxa are based on particular forms, parts, life-history stages, or preservational states. PBDB identifies these categories through the structured `flags` field, where `I` indicates an ichnotaxon, `F` a form taxon, and `IF` a combination of both (Uhen et al. 2026: 30-31). Records containing `I` and/or `F` were marked for exclusion from the primary target set. This affected 472 records.

The third audit step documented taxonomic uncertainty and broad taxonomic resolution. Records were flagged when they contained uncertainty markers such as `cf.`, `aff.`, or `?`, `informal` or `indet.` markers, or accepted classifications broader than genus level (Uhen et al. 2026: 9, 42). These flags were retained for documentation but were not used as automatic exclusion criteria. Broad or uncertain records can still provide evidence of a recorded non-avian dinosaur occurrence, especially when the accepted classification remains inside the target group. Excluding all such records would have removed many records only because their taxonomic resolution was broad or uncertain. However, records were still excluded if one of the other two exclusion criteria applied.

The final retention rule excluded records that were either avian-related or marked by PBDB as ichnotaxa or form taxa. All other records were retained, including records with documented taxonomic uncertainty or broad resolution. This led to 4,560 retained target records and 493 excluded records. The excluded records consisted of 21 avian-related records and 472 ichnotaxon or form-taxon records, with no overlap between the two exclusion categories.

The audited table was saved as `data/interim/pbdb_target_occurrences_audited.parquet`. It documents the original PBDB information together with the audit flags, matched avian terms, retention decision, and audit reason, so both retained and excluded records remain traceable.

### 3.3.2 Grid-based target-label construction

After the PBDB audit, the 4,560 retained target records were assigned to the thesis grid using their longitude and latitude coordinates and the boundary rule defined in Section 3.1.2. All retained records were successfully assigned to grid cells, so no records were lost during this step. The occurrence-level records were then aggregated to grid-cell level.

A cell received `target_label = 1` if it contained at least one retained PBDB target occurrence and `target_label = 0` otherwise. This produced 783 positive cells and 36,017 background-candidate cells. A zero label means that no retained target occurrence from the PBDB snapshot was assigned to this cell. It does not indicate a confirmed absence.

The grid-level table also stores `has_target_record` and `n_target_occurrences` for checks and reporting. Because both fields are derived directly from the target occurrences, they are not used as predictors. This prevents target leakage in the later modeling workflow. The grid-level target-label table was saved as `data/interim/grid_target_labels.parquet`.

### 3.3.3 Macrostrat feature construction

Notebook 01 loaded the saved Macrostrat JSONL responses, retained the latest response for each grid cell, and parsed the returned geologic-unit information. All 36,800 grid cells were represented. Macrostrat returned at least one unit for 33,536 cells and no unit for 3,264 cells. A no-record response means that the API returned no mapped geologic unit for the queried centroid. These cells remained part of the complete study grid.

The parsed unit-level table contained 33,545 records for the 33,536 cells with Macrostrat data. Most centroids returned one unit, while nine returned two. The complete parsed table was saved as `data/interim/macrostrat_units_parsed.parquet`, so the complete unit-level information remains available.

To create one geological feature row per grid cell, the first returned geologic map unit at each centroid was selected as a single-unit representation. This is a simplification because it does not represent all geological variation within a grid cell or all units returned at a centroid. Only nine centroids returned more than one unit, and each of these returned two. The number of returned units was retained as `n_macrostrat_units`, while the complete unit-level information is available in the parsed table.

Several geological predictor candidates were constructed from the first returned unit. `has_macrostrat_record` indicates whether a grid cell returned at least one Macrostrat record. The younger and older age bounds of the selected unit were retained as `macrostrat_t_age` and `macrostrat_b_age`. The standardized time interval associated with the unit was retained as `macrostrat_best_int_name`.

Boolean age-overlap features were created for the Mesozoic and its periods Cretaceous, Jurassic, and Triassic. These features indicate whether the geological unit overlaps any of the time intervals. The boundary values follow the International Chronostratigraphic Chart v2026/06. The Mesozoic is defined as 66.0 to 251.902 Ma, the Cretaceous as 66.0 to 143.1 Ma, the Jurassic as 143.1 to 201.4 Ma, and the Triassic as 201.4 to 251.902 Ma (International Commission on Stratigraphy 2026). The overlap check used a strict rule because a unit had to overlap an interval rather than only touch its boundary. For example, a unit that only touched the Mesozoic boundary at 66 Ma was not classified as overlapping the Mesozoic.

Lithology features were constructed from the standardized identifiers in the selected unit's `macrostrat_liths` field. The identifiers were resolved through the Macrostrat lithology definitions, which provide name, group, type, and broad class information. The data contained 96 lithology IDs and names, 13 types, eight non-empty groups, and three classes.

Name-level indicators were not retained because the name frequencies had a long-tail distribution. This means common names such as sandstone and shale occurred in many grid cells, whereas several specific names occurred in only one or a few cells. The group level was also not retained because it contained missing values and combined different classification concepts. 

The selected lithology representation therefore consists of three binary class indicators for sedimentary, igneous, and metamorphic lithologies. These provide broad lithological context. Thirteen binary type indicators were retained as well for more geological detail. All observed types occurred in at least 201 Macrostrat-covered cells. For each class and type, a binary indicator was set to `True` if at least one lithology identifier of the selected unit belonged to that category. The indicators are not mutually exclusive because one unit can contain several lithology identifiers. The numeric feature `n_lith_ids` records the number of unique standardized lithology identifiers attached to the selected unit. It is not interpreted as the complete lithological diversity of the grid cell.

The source-derived fields `macrostrat_unit_name`, `macrostrat_strat_name`, `macrostrat_lith`, and `macrostrat_liths` were retained in the intermediate Macrostrat table but excluded from the processed modeling dataset. The unit and stratigraphic names are high-cardinality descriptors, while the raw lithology fields would require additional encoding and partly duplicate the selected lithology features.

Cells without Macrostrat records were retained in the grid-level feature table. For these cells, `has_macrostrat_record` was set to `False`, the count features were set to zero, and the derived binary indicators were set to `False`. The source-derived descriptors, age bounds, and interval name remained missing. For these cells, the `False` indicators mean that no Macrostrat information was available.

The complete Macrostrat feature table was saved as `data/interim/macrostrat_grid_features.parquet`. A reduced in-memory table contains only the Macrostrat columns selected for modeling dataset construction. This reduced version was then combined with the PBDB target-label table to construct the initial modeling dataset.

### 3.3.4 Initial modeling dataset

The final construction step in Notebook 01 merged the grid-level PBDB target-label table with the selected Macrostrat features by `cell_id`. Both tables contained one row per grid cell, and no additional Macrostrat feature selection was performed during the merge.

The resulting dataset was saved as `data/processed/modeling_dataset_initial.parquet`. It contains 36,800 rows and 38 columns, retaining the complete study grid. The 38 dataset columns include one identifier, eight grid metadata fields, the response and target-derived fields, four geological numeric candidates, 21 geological binary candidates, and one geological categorical candidate. A compact overview of all features in the initial modeling dataset is provided in Table 1. The complete column-level dictionary, including definitions and documentation references, is also recorded in Notebook 01. Out of all cells, 783 have a positive target label, indicating at least one recorded non-avian dinosaur fossil occurrence. 36,017 cells are background-candidate cells with no recorded target fossil occurrence. Finally, 33,536 cells have a Macrostrat record and 3,264 do not.

<Table 1: table_01_initial_modeling_dataset_structure>

The initial modeling dataset is not yet the final training dataset. The final predictor matrix, treatment of missing geological values, background strategy, preprocessing, and spatial validation design are defined in Notebook 02. This keeps dataset construction separate from the later modeling and validation decisions.

## 3.4 Modeling sample, predictors, and preprocessing

The initial modeling dataset described in Section 3.3 contains the complete study grid. Notebook 02 therefore first defines the cells eligible for model development and evaluation, followed by the final predictor set, preprocessing workflow, and candidate model configurations. This distinction is necessary because the models use Macrostrat-derived geological information, which is not available for every grid cell.

### 3.4.1 Eligible modeling sample and background strategy

The eligible modeling sample was restricted to grid cells for which Macrostrat returned at least one geological unit. This rule retained 33,536 cells and excluded 3,264 cells without Macrostrat records. The excluded cells were not interpreted as low-potential locations. They were excluded because the required unit-level geological information was not available for these cells. Within the eligible sample, cells without a retained target occurrence remained background-candidate cells.

This led to 781 positive cells and 32,755 background-candidate cells that could be used for modeling. Two additional positive cells from the complete grid had no Macrostrat record and were therefore part of the excluded group. They remained documented as positive cells and were not reclassified as background-candidate cells. Like all other excluded cells, they also received no fossil potential score. Figure 2 visualizes the complete study grid and distinguishes eligible positive cells, eligible background-candidate cells, and cells excluded because no Macrostrat record was available.

<Figure 2: Spatial distribution of the eligible modeling sample and cells excluded because no Macrostrat record was returned. Eligible cells are separated into positive and background-candidate cells, while the two excluded positive cells are shown separately. Own illustration based on the thesis grid, PBDB target labels, and Macrostrat query results.>

All 32,755 eligible background-candidate cells were retained, so no random background subsampling was applied. This keeps the modeling sample deterministic and preserves the complete Macrostrat-supported modeling area. The background was also not restricted to cells with predefined geological properties. Such a restriction would use some of the same geological information that the models are intended to learn and would therefore define part of the expected geological favorability before model fitting. Using the same complete background sample for all model families also keeps their comparison based on the same cells.

A target-group background was not used either. Target-group approaches require records from a broader group that can represent comparable sampling effort and collection processes (Barber et al. 2022: 138-139; Phillips et al. 2009: 183, 193). No information about these processes were found, which is why no target-group background was used for this thesis. 

Positive cells represent about 2.3% of the eligible modeling sample. The resulting class imbalance is addressed through the evaluation metrics and through weighted and unweighted model configurations described below.

### 3.4.2 Final predictor set

The final predictor set was derived from the 38 columns in the initial modeling dataset. Unique identifiers, target-related fields, as well as the grid metadata columns `row`, `col`, `lng_min`, `lng_max`, `lat_min` and `lat_max` were excluded from the predictor matrix. This prevents target leakage and avoids passing fields to the model that are only needed for validation, mapping, or reproducibility.

The field `has_macrostrat_record` was also removed from the final predictor set. It was important for defining the eligible modeling area. After this restriction was applied, every remaining cell of the eligible modeling dataset had a Macrostrat record. The variable therefore became constant within this dataset and could no longer distinguish between cells.

The final predictor set contained 27 predictors. Six were numeric: `centroid_lng`, `centroid_lat`, `n_macrostrat_units`, `n_lith_ids`, `macrostrat_t_age`, and `macrostrat_b_age`. Twenty were binary geological predictors: four age-overlap indicators, three lithology-class indicators, and thirteen lithology-type indicators. The categorical predictor `macrostrat_best_int_name` was also retained.

Centroid longitude and latitude were intentionally retained as predictors. Their inclusion allows the models to learn not only geological relationships but also spatial structure. This may reflect regional geology, exposure, sampling history, database coverage, or other spatially structured processes. For this reason, the resulting model is not purely geological, and high scores cannot be attributed only to geological predictors.

### 3.4.3 Preprocessing workflow

The predictors had different data types and therefore required different preprocessing steps. The preprocessing was implemented as part of the model pipeline so that each training fold learned its preprocessing parameters only from its training data. This avoids using information from validation or test cells during preprocessing.

Numeric predictors were handled with median imputation followed by robust scaling. Median imputation was needed because the numerical Macrostrat age fields `macrostrat_t_age` and `macrostrat_b_age` still contained missing values within the eligible modeling area. Robust scaling was used to place numeric predictors on a comparable scale while reducing sensitivity to extreme values.

The categorical interval predictor `macrostrat_best_int_name` was first imputed with a fixed missing-value label and then one-hot encoded. Categories occurring in fewer than 10 training cells were grouped as infrequent, and the encoder was set up to handle categories not observed during fitting. These preprocessing steps were fitted only on the training data in each spatial validation round.

Binary predictors were passed through without scaling or encoding because they contained complete Boolean values and required no additional preprocessing.

### 3.4.4 Candidate model families and configuration design

The methodological motivation for the three model families is described in Section 2.3.7. Notebook 02 implemented Logistic Regression, Random Forest, and Histogram-Based Gradient Boosting as candidate model families. A `DummyClassifier` was evaluated on the same spatial folds as a no-skill baseline but was not eligible for final model selection.

The candidate models were evaluated through predefined configuration spaces rather than through one default setting per model family. For Logistic Regression, the regularization strength and class-weight option were varied. For Random Forest, the number of trees was fixed at 400, while maximum tree depth, minimum leaf size, the number of predictors considered at each split, and class weighting were varied. For Histogram-Based Gradient Boosting, the search varied the learning rate, number of boosting iterations, tree size, minimum leaf size, L2 regularization, and class weighting.

The initial comparison contained 54 candidate configurations. All 12 Logistic Regression combinations were evaluated, while 18 Random Forest and 24 Histogram-Based Gradient Boosting configurations were sampled from the predefined parameter spaces using a fixed random seed. Weighted and unweighted configurations were included for every model family. Logistic Regression and Histogram-Based Gradient Boosting used `balanced` as the weighted option, while Random Forest used `balanced_subsample`.

The configuration search was staged. For Logistic Regression, the number of configurations was small enough to evaluate completely. The tree-based search spaces were larger, so the initial comparison used reproducible samples from these spaces. This kept the computational workload manageable while still comparing different levels of model complexity and class-imbalance handling.

After the initial results were evaluated within the development region, additional configurations were planned only when there was a specific reason, such as a strong result at the boundary of a tested range or limited coverage around a promising configuration. Evaluating more configurations was therefore a potential methodological refinement step, not an unlimited search for better test performance. The held-out spatial test region remained unused during both stages.

The same final predictor set, preprocessing design, modeling sample, and spatial validation structure were used for all candidate configurations. This ensured that model comparisons reflected differences between model families and hyperparameter settings, not differences in input data or spatial validation design. The spatial validation and evaluation process used to compare and refine these configurations is described in the next section.

## 3.5 Spatial validation, model selection, and evaluation

The modeling cells are spatially structured, so a random cell-level split could place neighboring cells with similar characteristics in both training and validation data. As discussed in Section 2.3.4, this can lead to overly optimistic estimates of model performance (Roberts et al. 2017: 914-917; Valavi et al. 2019: 225-226). Notebook 02 used two validation levels: spatial cross-validation within a development region for model comparison and final configuration selection, and a separate test region to evaluate this final configuration.

### 3.5.1 Held-out spatial test region

Five fixed candidate regions were compared before the final test region was selected. The candidates were 70 × 70 grid-cell rectangles placed at the center and along the boundaries at the north, east, south, and west of the study area. Their location, number of eligible cells, and positive and background-candidate counts were inspected to ensure that the test region would be useful for a meaningful evaluation while leaving enough data for model development. No model performance was used to select the test region.

The southern candidate shown in Figure 3 was selected as the final test region. It contains 4,900 cells, including 131 positive and 4,769 background-candidate cells. The remaining development region includes 650 positive and 27,986 background-candidate cells, so 28,636 cells overall. After this partition was fixed, the southern test region was excluded from preprocessing, model comparison, hyperparameter refinement, and final configuration selection. It was used only after model selection for held-out evaluation and interpretation.

The test region therefore provides a separate regional evaluation of the selected workflow. However, it represents only one part of the study area and is not an independent field-validation dataset. It is used to examine whether the selected workflow can transfer to a part of the study area that was not used during model development.

<Figure 3: held_out_spatial_test_region.svg>

### 3.5.2 Spatial cross-validation within the development region

Model comparison and hyperparameter refinement were done using spatial cross-validation within the development region. Development cells were grouped into square blocks based on their grid row and column indices. Cells within the same block were always assigned to the same fold. This prevents neighboring cells inside one block from being split between training and validation data. The blocks and their fold assignments within the development region are shown in Figure 4.

<Figure 4: spatial_cross_validation_folds_and_blocks.svg>

Block widths from 10 to 40 grid cells were inspected without fitting any models. After comparing the number of blocks and the distribution of cells and positive cases across provisional folds, a block width of 25 grid cells was selected, which corresponds to approximately 2.5° in each direction. This provided a compromise between spatial separation and usable fold composition.

The blocks were assigned to five folds using `StratifiedGroupKFold` with a fixed random seed. The target labels were used to keep class proportions somewhat similar across folds, while each spatial block remained intact. In each round, four folds were used for training and one for validation. A fold could contain several blocks from different parts of the development region.

This approach keeps nearby cells within the same 25 × 25 block together, but it does not provide a spatial buffer between training and validation blocks. It reduces local mixing compared with random cell-level cross-validation without making the folds completely spatially separated.

### 3.5.3 Evaluation metrics and selection rule 

The evaluation metrics were fixed before model fitting. Average Precision was the primary selection metric because the positive class was small and the main interest was whether positive cells received high scores. ROC-AUC was used as a secondary metric. The reasons for this choice were discussed in Section 2.3.6. A `DummyClassifier` provided the no-skill reference by using the training-fold class proportions, but it was not eligible for final model selection.

Candidate configurations were ranked mainly by mean Average Precision across the five spatial folds. ROC-AUC and fold-to-fold variation were used as supporting information. A difference of at most 0.001 in mean Average Precision was treated as a practical tie. Within this tolerance, a simpler configuration could be preferred even if its mean Average Precision was slightly lower. The tolerance was a simple decision rule, not a statistical confidence interval.

### 3.5.4 Model comparison and targeted refinement

The 54 initial candidate configurations were first evaluated using the fixed development-region folds. Based only on these results, targeted refinements were then performed for each model family. Logistic Regression was extended beyond one regularization boundary, the remaining predefined Random Forest combinations were completed, and Histogram-Based Gradient Boosting received a small local refinement around its strongest initial configuration. The held-out test region was still not used during this refinement search stage.

In total, the formal search compared 91 candidate configurations: 54 in the initial stage and 37 in the targeted refinement stage. The `DummyClassifier` is not included in this count. The highest mean Average Precision was achieved by a Random Forest with unrestricted tree depth. A second Random Forest with a maximum depth of 24 scored only 0.0004 lower and therefore fell within the 0.001 practical-tie tolerance. This depth-limited model was selected because it restricts model complexity, while achieving almost the same cross-validation performance.

After this formal model selection, a small number of further configurations were explored to test whether any of these would lead to clearly better results. These checks were not part of the formal model-selection procedure. In this exploratory search, one additional Random Forest setting had a slightly higher mean Average Precision, but the improvement was mainly driven by one fold and showed greater fold-to-fold variation. This exploratory search did not change the previous model-selection process or the final selected model configuration.

### 3.5.5 Held-out evaluation and predictor-importance analysis

After model selection, a new copy of the selected pipeline was fitted on the complete development region. This learned the preprocessing parameters and fitted the Random Forest using the development data only. The pipeline was then applied unchanged to the southern test region. Model performance in this test region was also evaluated using Average Precision and ROC-AUC, and the results are reported in Chapter 4. No predictor, preprocessing rule, model family, or hyperparameter was changed after the test results were inspected.

Permutation importance was then calculated on the test region using Average Precision as the scoring metric. Each of the 27 original predictors was shuffled 20 times while the fitted pipeline remained unchanged. Importance was calculated before preprocessing at the original-predictor level, so the categorical interval predictor was evaluated as one predictor rather than as separate encoded columns. The resulting values describe how strongly the fitted model relied on each predictor in the southern test region. They do not represent general geological importance.

## 3.6 Final mapping and stability comparison workflow

Notebook 03 used the selected workflow and model from Notebook 02 to create the final fossil potential map and additional comparison outputs. The predictor set, preprocessing, selected model, and hyperparameters were treated as fixed, and no further model selection or tuning was performed.

Notebook 03 had two main purposes. First, the selected workflow was fitted on all eligible modeling cells to create the final fossil potential map. Second, a comparison surface based on out-of-sample scores was created to examine the stability of the final ranking.

### 3.6.1 Final fit and fossil potential scores

The final workflow included the preprocessing pipeline and the selected model from Notebook 02. It was fitted on all 33,536 eligible modeling cells that were previously part of the development region or the southern test region. This final fit was performed only after model selection and evaluation on the test region had been completed.

Using all eligible cells for the final fit means that the complete available dataset could contribute to the final fossil potential map. But it also means that the resulting scores cannot be used as an additional evaluation of model performance because all cells were used for fitting. Model performance is therefore assessed using the spatial cross-validation and held-out test results from Notebook 02, while the scores from Notebook 03 are used to create the final ranking and map.

For each modeled cell, the final workflow generated a positive-class score. This score is interpreted as relative fossil potential, not as an absolute probability of fossil occurrence. The model was trained with presence-background labels, so a background-candidate cell is a cell without a retained target record rather than a confirmed absence.

Each modeled cell also received a percentile rank among all 33,536 modeled cells. These ranks were used later to compare the final map with the comparison surface because it focuses on relative position within the score distribution. This is useful when comparing the final surface with comparison scores generated by different fitted models.

Each modeled cell also received a percentile rank among all 33,536 modeled cells. These ranks were used for the later stability comparison because they describe relative position within each score distribution. This is useful when comparing the scores because they were generated by different fitted models.

### 3.6.2 Complete map construction

The final scores were joined back to the complete study area grid with its 36,800 cells. The 33,536 modeled cells retained their fossil potential scores, while the 3,264 cells without Macrostrat support remained unscored. A missing score therefore means that a cell was not modeled, not that it has low fossil potential.

The resulting score grid was used to create two map versions. The main map shows the fossil potential scores without occurrence markers. A second version adds the recorded positive cells as spatial reference points. The 781 modeled positive cells were shown on the score map, while the two positive cells without Macrostrat support were displayed separately because they have no fossil potential score.

The occurrence overlay is used only for spatial context. It does not provide another performance evaluation because the final model was fitted on all eligible cells before the map was created.

### 3.6.3 Comparison surface from out-of-sample scores

A separate comparison surface was created to examine whether the final ranking was stable when compared with out-of-sample scores. For the 28,636 development cells, the saved five-fold spatial cross-validation design from Notebook 02 was repeated. In each fold, the selected pipeline was fitted on all cells of the other four folds and used to score the excluded fold. This produced one out-of-fold score for every cell that was part of the development region. The reproduced fold metrics were checked against the saved Notebook 02 results to verify that the same validation results were reconstructed.

The 4,900 southern test cells already had held-out scores from Notebook 02, so these scores were reused instead of being recalculated. Combining the development out-of-fold scores with the saved test-region scores produced one comparison score for each of the 33,536 modeled cells.

A percentile rank was also calculated across all modeled cells. The comparison surface is not a second final fossil potential map. Its purpose is to provide an alternative ranking based on out-of-sample scores for the later stability comparison.

### 3.6.4 Stability comparison

The final and comparison surfaces were compared mainly through their rankings rather than through raw score differences. The final scores come from one model fitted on all eligible cells, while the comparison scores come from several fold-specific models and the saved held-out evaluation. Their raw score scales can therefore differ even when they rank cells similarly.

The main question was whether the two surfaces ranked similar cells and regions highly. Strong agreement would support the interpretation that the final ranking is broadly stable under this comparison. Weak agreement would indicate that a score is more sensitive to the fitted model that was used. The comparison included raw-score and rank correlations, percentile-rank differences, and overlap among the highest-ranked cells. 

This stability comparison does not replace the held-out evaluation from Notebook 02. Its purpose is only to examine how similar the final ranking is to a ranking based on out-of-sample scores.

### 3.6.5 High-potential background candidates

The final step identified high-potential background candidates among the modeled cells. These were cells with `target_label == 0` that ranked highly in both the final surface and the comparison surface. The top 10% and top 5% groups were first selected separately from all 33,536 modeled cells in each ranking. The corresponding final and comparison groups were then intersected, after which positive cells were removed.

The resulting top 10% candidate set therefore contains background-candidate cells that fall within the top 10% of all modeled cells in both rankings. The stricter top 5% set applies the same rule at the 5% level and is a subset of the top 10% set.

These cells are interpreted as high-potential background candidates, not as newly discovered fossil localities. Their selection indicates that they rank highly under both scoring approaches despite having no retained target occurrence in the PBDB snapshot.

For additional interpretation, the centroid-to-centroid distance from each modeled background-candidate cell to the nearest of all 783 positive cells was calculated using haversine distance. This included the two positive cells without model support. This distance was not used as a predictor and did not affect the fossil potential scores or candidate definition. It was calculated only to examine whether high-potential candidates mainly occur close to recorded positive cells or also occur farther away.

The final maps, stability comparison, and high-potential candidate results are reported in Chapter 4 and interpreted further in Chapter 5.

# 4 Results

This chapter presents the results of the spatial fossil potential modeling workflow. It first summarizes the modeling and evaluation sample and then presents the model comparison, held-out test performance, predictor contributions, final fossil potential map, stability comparison, and high-potential background candidates.

## 4.1 Modeling and evaluation sample

Table 2 summarizes the grid cells used for modeling and evaluation. The complete study grid contains 36,800 cells, of which 33,536 had Macrostrat support and were eligible for modeling. The remaining 3,264 cells stayed part of the study area but were not modeled and did not receive fossil potential scores.

<Table 2: table_02_final_modeling_and_evaluation_sample_summary.md>

The eligible modeling sample contains 781 positive cells and 32,755 background-candidate cells. Positive cells therefore represented about 2.33% of the modeled sample, which shows the strong class imbalance that was considered when the evaluation metrics were chosen.

The 3,264 cells without Macrostrat support include two positive cells and 3,262 cells without retained target occurrences. These cells are outside the modeled area because the required geological information was unavailable. Therefore, they did not receive a fossil potential score and should not be interpreted as low-potential areas.

The 33,536 eligible cells were divided into a development region and the southern test region. The development region contained 28,636 cells, including 650 positive and 27,986 background-candidate cells. The test region contained 4,900 cells, including 131 positive and 4,769 background-candidate cells. Model comparison and configuration selection used only the development region, while the southern region was used after model selection for the held-out evaluation.

These two data partitions have different roles in the following results. Development-region results describe model comparison and selection, while the southern test region provides the separate regional evaluation of the selected workflow. The final fossil potential map presented later is based on a workflow fitted on all eligible cells. It is therefore a mapping output rather than another performance evaluation.

## 4.2 Model comparison and selected workflow

The formal model comparison includes 91 candidate configurations across Logistic Regression, Random Forest, and Histogram-Based Gradient Boosting. The highest mean spatial cross-validation Average Precision within each family is 0.1086 for Logistic Regression, 0.1220 for Random Forest, and 0.1190 for Histogram-Based Gradient Boosting. The targeted refinements did not improve the best result within any of the three model families. Random Forest therefore produces the highest mean Average Precision in the complete formal comparison.

The highest overall mean Average Precision is achieved by `random_forest_17` of the initial search stage, which left tree depth unrestricted. The second-ranked configuration was `random_forest_06` of the initial search stage, which achieves a mean Average Precision only 0.0004 lower. This difference is within the predefined practical-tie tolerance of 0.001. The two configurations use the same number of trees, minimum leaf size, predictor-sampling rule, and class weighting. However, they differ in maximum tree depth as `random_forest_17` was unrestricted and `random_forest_06` used `max_depth=24`.

The depth-limited configuration of `random_forest_06` was therefore selected because it sets a restriction on model complexity while achieving almost the same cross-validation performance. This selected model uses 400 trees, a maximum depth of 24, a minimum leaf size of five, square-root predictor sampling at each split, and balanced class weights within each bootstrap sample. Table 3 summarizes the selected configuration and its spatial cross-validation performance within the development region.

The selected Random Forest achieves a mean spatial cross-validation Average Precision of 0.1216, with a standard deviation of 0.0424 across the five folds. This is about 5.35 times the no-skill Average Precision reference of 0.0227. Its mean ROC-AUC is 0.8498, with a standard deviation of 0.0306. The results therefore show better-than-baseline ranking of positive cells within the development-region spatial cross-validation, while the fold variation shows that performance differed across the spatial validation folds.

These results describe model comparison and selection within the development region. The southern test region was not used during this process. Its separate held-out evaluation is reported in Section 4.3.

<Table 3: table_03_selected_model_and_spatial_cv_summary.md>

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

## 4.5 Final fossil potential map

The final workflow generated fossil potential scores for all 33,536 eligible modeling cells. The distribution of these scores is summarized in Table 6.

<Table 6: table_06_final_score_distribution_summary.md>

The fossil potential scores range from 0.0017 to 0.9632. The median score is 0.0710, while the mean is higher at 0.1681, showing that the distribution is concentrated toward lower values, while a smaller group of cells has substantially higher scores. The 90th percentile is 0.5193 and the 99th percentile is 0.8420. No modeled cell has an exact score of zero or one.

Figure 8 shows the final fossil potential scores across the complete study area. Higher scores form bands and clusters, especially in the interior and eastern parts of the study area. The western part mainly contains lower-scoring cells, together with areas that were not modeled.

<Figure 8: final_fossil_potential_map_without_occurrences.svg>

Not-modeled cells must be interpreted separately from low-scoring cells. Low-scoring cells were included in the fitted workflow and received a fossil potential score. Not-modeled cells received no score, so the grey areas in Figure 8 therefore represent missing model support.

The mapped values represent relative fossil potential within the modeled area, not absolute probabilities of fossil occurrence. Higher values indicate that cells are ranked more highly by the final fitted workflow, while lower values indicate a lower relative ranking. The spatial pattern reflects the combined information used by the selected model, including both geological predictors and spatial coordinates.

Figure 9 shows the same final fossil potential surface with the recorded positive cells added for spatial reference. Many modeled positive cells occur within or near higher-scoring areas. However, the final workflow was fitted on all eligible cells, including these positive cells. The overlay is therefore not an additional validation result.

<Figure 9: final_fossil_potential_map_with_occurrences.svg>

The two positive cells without Macrostrat support are shown with a different marker because they were outside the modeled area and therefore received no fossil potential score.

Overall, the final surface provides a structured relative ranking of the 33,536 modeled cells. It can be used to identify areas with comparatively higher fossil potential under the selected workflow, but it is not a map of absolute probabilities for fossil occurrence. The broader interpretation of the spatial pattern is discussed in Chapter 5.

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

## 4.7 High-potential background candidates

The final step identified high-potential background candidates among the modeled cells. For each scoring surface, the top 10% and top 5% groups were first selected from all 33,536 modeled cells. The corresponding final and comparison groups were then intersected, after which positive cells were removed. The remaining candidates are therefore background-candidate cells that rank highly under both scoring approaches.

As already described in the last section, each top-10% group contains 3,354 cells, with 2,322 cells shared between the two surfaces. Of these shared cells, 402 are positive, leaving 1,920 high-potential background candidates. These represent about 5.9% of all 32,755 modeled background-candidate cells.

For the stricter top-5% groups, 759 of 1,677 cells are shared. After removing 201 positive cells, 558 high-potential background candidates remain, corresponding to about 1.7% of the modeled background-candidate cells. The top-5% candidate group is a subset of the top-10% group.

Table 8 summarizes the score and rank characteristics of all modeled background-candidate cells and the two high-potential candidate groups.

<Table 8: table_08_high_potential_background_candidate_summary.md>

The high-potential candidates also achieve higher positions in both rankings than the modeled background-candidate set as a whole. Across all modeled background-candidate cells, the median final and comparison percentiles are 0.4884 and 0.4893. The corresponding medians were 0.9457 and 0.9597 for the top-10% candidates and 0.9715 and 0.9810 for the top-5% candidates. Every top-10% candidate also ranked above the 0.90 percentile level in both surfaces, while every top-5% candidate ranked above 0.95 in both.

The high-potential groups also show smaller differences between the two rankings. The median absolute percentile-rank difference was 0.0558 for all modeled background-candidate cells, compared with 0.0265 for the top-10% candidates and 0.0134 for the top-5% candidates. The highest-potential candidate groups therefore show closer agreement between the final and comparison rankings than the modeled background-candidate set overall.

Figure 11 shows the spatial distribution of the high-potential background candidates. The map distinguishes the stricter top-5% subset from the remaining top-10%-only candidates. Recorded positive cells are added as spatial reference points but are not part of the candidate sets.

The high-potential candidates are also closer to recorded positive cells than modeled background-candidate cells overall. The median nearest-positive distance is 78.23 km across all modeled background-candidate cells, compared with 15.79 km for the top-10% candidates and 13.83 km for the top-5% candidates. About 71.2% of the top-10% candidates and 80.3% of the top-5% candidates are within 25 km of a recorded positive cell, compared with 18.4% of all modeled background-candidate cells. The distance calculation used all 783 positive cells as reference points, including the two positive cells without model support. 

<Figure 11: high_potential_background_candidates.svg>

Table 9 summarizes the distances from modeled background-candidate cells to the nearest recorded positive cell.

<Table 9: table_09_distance_to_positive_summary.md>

These results show that the high-potential candidate sets consist of background-candidate cells that rank highly under both scoring approaches and are generally much closer to recorded positive cells than the background-candidate set overall. They remain model-based candidate areas rather than confirmed fossil localities. Their interpretation in relation to the existing fossil occurrence structure is discussed further in Chapter 5.

# 5 Discussion

This chapter discusses the results in relation to the research questions in Section 1.4, the methodological design, and the related work described in Chapter 2. The results are interpreted within the presence-background design and are not treated as evidence of true fossil presence or absence. Instead, the discussion focuses on what the results show about relative fossil potential and the limitations of the workflow.

The chapter first discusses the findings in relation to the five research questions. It then interprets the final fossil potential map, relates the workflow to previous fossil potential and geospatial modeling studies, discusses methodological limitations, and outlines practical implications and directions for future work.

## 5.1 Results in relation to the research questions

### 5.1.1 Integration of PBDB and Macrostrat data

The first research question asked how PBDB occurrence records and Macrostrat geological data can be integrated into a reproducible grid-based presence-background dataset for non-avian dinosaur fossil potential modeling. The results show that this can be achieved by using grid cells as a common unit. PBDB records define which cells contain retained target occurrences, while Macrostrat provides geological information for the same grid cells.

Reproducibility is supported by the use of fixed data snapshots, documented query parameters, an audit of the PBDB records, and transparent geological feature construction. Saving a fixed PBDB snapshot is especially important because PBDB is a dynamic database whose contents can change over time (Uhen et al. 2026: 4).

However, the integration is still a simplification. PBDB provides documented fossil occurrence records rather than a survey of every grid cell, which means that cells without a retained target record cannot be treated as a confirmed fossil absence. Macrostrat also provides broad, standardized geological information collected from existing geological sources. Peters et al. (2018: 1394-1396, 1400) note that such geological information can contain uncertainty and that geological maps represent interpretations of the underlying geology. In this thesis, the centroid coordinates of each grid cell were queried and the first returned unit was used for geological representation. This simplifies the geological variation that may occur within a cell.

The integration was also limited by Macrostrat coverage. Geological data was available for 33,536 of the 36,800 grid cells, while 3,264 cells returned no Macrostrat unit and were therefore not included in the modling sample. This also affected two positive cells that retained their positive status but received no fossil potential score. 

Overall, Research Question 1 can be answered positively. PBDB and Macrostrat can be combined into a reproducible grid-based presence-background dataset when the spatial unit, target definition, data snapshots, and geological feature construction are defined transparently. However, the resulting dataset remains a simplification that depends on the available database records, Macrostrat coverage, the selected grid resolution, and the centroid-based representation of geology.

### 5.1.2 Model performance under the presence-background design

The second research question asked how well the selected spatial machine-learning models can distinguish grid cells with recorded non-avian dinosaur occurrences from background-candidate cells under the chosen presence-background design. The results show that the models learned useful ranking patterns, but they did not clearly separate the two groups across the full ranking.

Overall, the two tree-based model families performed best among the three tested model families. The final selected Random Forest reached a mean spatial cross-validation Average Precision of 0.1216, compared with a no-skill reference of 0.0227. Its mean ROC-AUC was 0.8498. The Average Precision was therefore about 5.35 times the reference level. These results show that recorded positive cells tended to receive higher scores than background-candidate cells, although the ranking is not perfect.

The held-out southern test region showed the same general pattern. Average Precision reached 0.1988, which is about 7.44 times the reference level of 0.0267. ROC-AUC was 0.8666, so both evaluation metrics were higher in the test region than the development region mean values. However, this should not be interpreted as evidence that the workflow generally performs better on unseen data, because performance can vary between spatial regions. This regional variation is discussed further in Section 5.1.3.

The precision–recall curve provides additional information about the held-out ranking. Precision was very high for a small number of the highest-ranked cells but declined quickly as recall increased. The curve nevertheless remained above the positive-share reference for almost the entire recall range. At very high recall, precision moved closer to the reference level. This shows that the workflow was most selective near the top of the ranking, while identifying most recorded positive cells required including many background-candidate cells. Precision–recall evaluation is especially useful for imbalanced datasets because its baseline depends on the positive-class proportion and it makes early ranking performance visible (Saito and Rehmsmeier 2015: 5-7, 12-14).

These results must still be interpreted within the presence-background design because background-candidate cells are not confirmed fossil absences. The model distinguishes cells with retained target records from cells without retained target records in the selected PBDB snapshot. Its performance measures how well it ranks these observed labels, not how accurately it separates truly fossil-bearing from truly fossil-free locations.

Overall, Research Question 2 can therefore be answered positively but with an important limitation. The selected workflow distinguishes recorded positive cells from background-candidate cells better than the no-skill reference and provides a useful relative ranking. In the southern test region, this ranking was especially selective among the highest-scoring cells. However, the workflow does not provide a complete separation of the two groups, and the scores cannot be used as absolute probabilities of fossil occurrence.

### 5.1.3 Interpretation of spatial validation

The third research question asked how model performance should be interpreted when validation accounts for spatial structure and in relation to the intended use and limitations of the fossil potential map. The results show that spatial validation provides a useful approach to evaluate how well the workflow transfers to different parts of the available dataset. However, it does not provide independent validation of the final map.

The spatial validation design reduces an important problem of random cell-level splitting. Nearby cells can share similar geological and spatial characteristics, so placing them in both training and validation data can make performance appear better than it would be when predicting to more spatially separated areas. Roberts et al. (2017: 914-917) show that spatial dependence can lead to overly optimistic error estimates under random cross-validation and that spatial blocking can provide a better test when prediction to new locations is intended.

In this thesis, spatial cross-validation was used within the development region, while the southern test region remained separate from model selection and preprocessing decisions. The variation in the results within the development region shows that model performance was not the same across the spatial validation folds. The mean Average Precision across the five folds was 0.1216, but one fold achieved an Average Precision of 0.1957. The Average Precision of 0.1988 in the southern test region is therefore only slightly higher than the best development fold. This does not show that performance generally improves on unseen data.

The spatial cross-validation design also has limits. Cells within each 25 × 25-cell block were kept together, but there was no spatial buffer between blocks. The folds therefore reduced direct mixing of nearby cells within the same block, but they did not create complete spatial separation between all training and validation cells. In addition, Roberts et al. (2017: 915, 917) note that spatial blocking can also change the predictor conditions that are available to the model and may test extrapolation when held-out areas differ from the training data. This means that spatial validation results depend on the chosen spatial partition and should not be treated as a general measure of model performance.

The held-out southern region still provides a useful separate regional evaluation because it was not used during model development. Its positive result shows that the selected workflow can transfer to one spatially separate part of the study area. But as this region only represents one part of the Western United States, it cannot show that the same performance would occur in every other region or under a different spatial split.

Spatial validation is also not the same as validating the accuracy of the final fossil potential map. Wadoux et al. (2021: 2-5) argue that unbiased estimates of map accuracy require a probability-based validation sample. Such a field sample was not available for this thesis. The spatial cross-validation and held-out test therefore evaluate the workflow under the available PBDB-based labels and the chosen validation design, not whether the final map correctly identifies true fossil-bearing locations.

The stability comparison from Section 4.6 provides additional information. The overall rank agreement between the final and comparison surfaces shows that the broad ranking is relatively stable under the two scoring approaches. At the same time, the lower overlap among the highest-ranked cells indicates greater sensitivity at the top of the ranking. This comparison helps to interpret the final map, but it does not provide an independent performance estimate.

Overall, Research Question 3 can be answered by interpreting the results in context of the spatial validation approach used in this thesis. This approach is more appropriate than a random cell-level split and shows that the selected workflow can rank recorded positive cells in spatially separated regions. However, the results depend on the chosen spatial partitions and do not prove field accuracy or guarantee the same performance across the entire study area.

### 5.1.4 Predictor contribution and model behavior

The fourth research question asked which spatial and geological predictors contributed most to the selected model’s fossil potential ranking in the held-out test region. The permutation-importance analysis showed that longitude, Macrostrat top age, Macrostrat interval name, organic lithology, and latitude contributed most to the ranking.

The permutation-importance values of `macrostrat_t_age` and `macrostrat_best_int_name` show that geological age information was important for the selected workflow. This is consistent with the temporal focus of the thesis because the target group is limited to Mesozoic non-avian dinosaurs. Geological age therefore helps the model to distinguish recorded positive cells from background-candidate cells based on their geological context.

At the same time, longitude and latitude were also among the strongest predictors. This shows that the workflow relied on spatial information as well, which can help the model to capture broad regional patterns. However, these patterns may reflect several different processes. Dinosaur fossil records are influenced by factors such as geological outcrop, land cover, preservation, sampling, and discovery conditions (Dean et al. 2025: 1973, 1979-1980; Starrfelt and Liow 2016: 1-2). The importance of the coordinates means that the final fossil potential map should not be interpreted as a purely geological map.

The lithology predictor `type_organic` also had a relatively strong contribution. This result should be interpreted carefully. It shows that the fitted workflow used this predictor when ranking cells in the held-out region, but it does not mean that organic lithology directly causes dinosaur fossil occurrence. The predictor may also be related to particular mapped units, spatial regions, or other variables included in the model.

Several other predictors had smaller or near-zero permutation-importance values. These values do not mean that the corresponding geological properties are generally unimportant for dinosaur fossils. The permutation-importance analysis only describes how strongly the fitted workflow relied on the predictors in the test region. Predictors can also contain similar information, so one variable may appear less important when another related variable already contributes to the prediction (Breiman 2001: 24).

Overall, Research Question 4 shows that the selected workflow relied on a combination of spatial position and geological information. Geological age variables were among the strongest geological predictors, while the importance of longitude and latitude shows that broad spatial structure also played a meaningful role. These results help to explain the model’s ranking behavior, but they should not be interpreted as general geological importance for fossil occurrence.

### 5.1.5 High-potential background candidates

The fifth research question asked which areas are identified as relatively high-potential background regions and how these areas should be interpreted given the limitations of the fossil record, data sources, and modeling approach. The workflow identified 1,920 high-potential candidates in the top-10% group and a stricter subset of 558 top-5% candidates.

These candidates were not selected only from the final fossil potential map. A cell had to rank highly in both the final and comparison surfaces and also had to be a background-candidate cell. This means that the selected cells combine high relative fossil potential with agreement between the two scoring approaches. The smaller percentile-rank differences of these high-potential groups also show that their rankings are more stable under this comparison than those of all background-candidate cells.

However, the distance results indicate that the high-potential candidates should be interpreted with caution. The median distance to the nearest recorded positive cell is 78.23 km for all modeled background-candidate cells, but only 15.79 km for the top-10% candidates and 13.83 km for the top-5% candidates. In addition, 71.2% of the top-10% candidates and 80.3% of the top-5% candidates are within 25 km of a recorded positive cell. The high-potential candidates are therefore strongly connected to the existing fossil occurrence pattern.

This does not mean that the candidates are invalid. The workflow was designed to identify background-candidate cells that resemble recorded positive cells under the selected spatial and geological predictors. However, the close distance to known occurrences means that the candidate map should not be interpreted as independent evidence for entirely new fossil-bearing regions. The importance of longitude and latitude in Section 5.1.4 also supports this cautious interpretation because the model partly learns broad spatial structure.

The recorded fossil pattern itself is also incomplete and affected by preservation, exposure, sampling, and discovery processes. Starrfelt and Liow (2016: 1-2) describe dinosaur fossil records as the result of an incomplete sampling process, while Dean et al. (2025: 1973, 1979-1980) show that dinosaur detection can depend on geological outcrop and present-day surface conditions. The high-potential candidate pattern may therefore reflect both geological fossil potential and the spatial structure of where fossils have already been preserved, exposed, discovered, and recorded.

Overall, Research Question 5 can be answered by identifying two groups of background-candidate cells that rank highly under both scoring approaches. These cells can be treated as model-based priorities for further investigation, especially the stricter top-5% group. However, their close relationship with existing positive cells means that expert geological review, more detailed local data, and field validation would be needed before stronger conclusions could be made.

## 5.2 Interpretation of the final fossil potential map

The final fossil potential map should be interpreted as a relative ranking of Macrostrat-supported grid cells, not as a map of absolute probabilities of fossil occurrence. This follows from the presence-background design of the thesis. Positive cells contain retained PBDB target occurrences, while background-candidate cells only indicate that no retained target occurrence was recorded in the selected PBDB snapshot. A higher score therefore means that a cell was ranked as more similar to recorded positive cells under the selected predictors.

The map shows a clear spatial structure. Higher scores mainly occur in clusters in the interior and eastern parts of the study area, while much of the western and coastal area has lower scores or was not modeled. This pattern is not a reconstruction of where dinosaurs lived during the Mesozoic. The workflow models the present spatial pattern of recorded fossil occurrences in combination with the available geological and spatial predictors. As discussed in Sections 5.1.4 and 5.1.5, this pattern can reflect geological conditions and spatial structure, but also the existing fossil record, which is affected by sampling effort.

The distinction between low-scoring and not-modeled cells is also important. Low-scoring cells had sufficient Macrostrat support to be included in the model and received relatively low fossil potential scores. In contrast, not-modeled cells did not receive a score because the required Macrostrat information was unavailable. Missing scores should therefore not be interpreted as low fossil potential and different Macrostrat query parameters may even return geological data for the excluded cells. 

The comparison between the final and comparison surfaces provides more context for interpreting the map. Their strong overall rank agreement shows that the broad fossil potential pattern is relatively stable under two different scoring approaches. However, agreement was lower among the highest-ranked cells, especially for the top-5% group. The map is therefore more suitable for interpreting broad relative patterns than for identifying the exact rank of an individual cell.

The high-potential background candidates provide a more focused use of the map. These cells rank highly in both scoring approaches and can therefore be viewed as model-based priorities for further investigation. But Section 5.1.5 also described that they are strongly connected to the existing fossil occurrence pattern. They should therefore not be seen as discoveries of entirely new fossil-bearing regions.

Overall, the main value of the final fossil potential map is that it converts PBDB occurrence data, Macrostrat geological information, and spatial information into a reproducible relative ranking across the supported study area. This ranking can help to identify broader areas and individual background-candidate cells that may deserve closer investigation. At the same time, the interpretation still depends on the selected data sources, grid resolution, predictors, validation design, and presence-background design. The map should therefore be used as a data-driven approach to prioritize certain areas, but it is not a replacement for detailed geological assessment or field validation.

## 5.3 Relation to previous fossil potential and geospatial modeling work

The results of this thesis fit into a broader group of studies that use spatial data to support fossil locality prediction or fossil potential mapping. Previous studies have shown that fossil potential modeling can use different data sources and methods, including remote sensing, GIS-based suitability analysis, machine-learning classification, and presence-background modeling. This thesis follows the same general idea, as known fossil occurrences are compared with spatial and geological information, and the model is then used to rank other areas.

At the same time, the workflow differs from many earlier studies in its scale and data sources. For example, some previous fossil prediction studies focused on local study areas, specific formations, or remotely sensed surface conditions. In contrast, this thesis used public PBDB occurrence records and Macrostrat geological information across a broader Western United States study area. This made the workflow more reproducible and easier to inspect, but it also reduced local geological detail. The model could not use the same level of field knowledge, formation-specific mapping, or local surface information that a smaller study might include.

The results support the idea that fossil potential modeling is useful, but only when its limits are clear. The selected Random Forest performed better than a no-skill reference, and the held-out test result showed that the workflow could rank recorded positive cells above background-candidate cells in one separate spatial region. This is consistent with previous fossil prediction work showing that spatial models can identify areas that resemble known fossil localities. However, the results also show that the task remains difficult. Average Precision improved clearly over the baseline, but it was still far from perfect. This fits the general problem described in Chapter 2. Fossil data are incomplete, background cells are not true absences, and fossil discovery depends on many factors that are only partly represented in the available predictors.

The strong role of geological age information also fits the literature background. Dinosaur fossil potential is closely connected to whether rocks are from relevant time intervals and whether their geological setting could preserve terrestrial vertebrate remains. In this thesis, Macrostrat top age and Macrostrat interval name were among the strongest predictors in the permutation importance analysis for the test region. This supports the use of geological data as an important part of fossil potential modeling. However, the results also show that geological predictors alone do not explain the full pattern.

The coordinate predictors were also important. This connects to earlier discussions of sampling and discovery bias. Fossil records are spatially uneven because geology, exposure, access, field history, and database coverage are uneven. Longitude and latitude may help the model capture broad regional structure, but they also make interpretation more cautious. A high score may reflect geological conditions, but it may also reflect that the cell lies in a region with more known fossil occurrences, better exposure, or stronger database coverage. This is why the final map should not be interpreted as a purely geological fossil potential map.

The thesis also connects to presence-background and species-distribution-style fossil prediction studies. Like those studies, it does not use confirmed absence data. Instead, it compares known occurrence cells with background-candidate cells. The results show why this choice is appropriate but also limiting. It allows modeling when true absences are unavailable, but it means that performance values and high-scoring background cells must be interpreted as relative rankings rather than confirmed fossil predictions.

Compared with studies that use field validation or local expert refinement, this thesis remains more limited in practical confirmation. It does not test predicted candidate areas in the field. Therefore, its main contribution is not the discovery of new fossil localities. Its contribution is a reproducible open-data workflow that shows how PBDB and Macrostrat can be combined, evaluated with spatial validation, and interpreted cautiously as a relative fossil potential surface.

Overall, the thesis supports previous work showing that spatial modeling can help organize fossil search information. It also reinforces the need for caution. Fossil potential maps are useful when they are treated as tools for ranking and prioritizing areas. They become misleading if they are treated as maps of confirmed fossil presence or as reconstructions of ancient dinosaur distributions.

## 5.4 Methodological limitations

Several methodological limitations must be considered when interpreting the results. These limitations do not make the workflow unusable. Instead, they define what kind of claims can be made from the analysis and what kind of claims would require additional data.

The first limitation is the use of PBDB occurrence records as the fossil data source. PBDB provides documented fossil occurrence records, but it does not provide a complete survey of all places where non-avian dinosaur fossils are present or absent. A grid cell without a retained PBDB target record may be a true absence, but it may also be unsampled, poorly exposed, inaccessible, or missing from the database. For this reason, the thesis uses a presence-background design rather than a presence-absence design. This is appropriate for the available data, but it also means that model performance cannot be interpreted as performance in separating true fossil-bearing cells from true fossil-free cells.

The second limitation concerns the geological representation from Macrostrat. Macrostrat made it possible to add reproducible geological information to every supported grid cell, but the representation is simplified. The workflow used centroid-based queries and the first returned geological unit as the main surface geology representation. This does not capture all geological variation within a grid cell. A cell may contain several units, local exposures, covered areas, or lithological details that are not represented by the centroid query. Therefore, the Macrostrat predictors should be understood as broad geological context, not as a complete local geological assessment.

The grid design is another important simplification. The 0.1° grid creates a consistent modeling unit, but it also combines information within each cell. A single positive label can represent one or many retained occurrence records, and the exact locality conditions inside the cell are not modeled separately. In addition, the grid is defined in longitude and latitude degrees, so the cells have the same angular size but not exactly the same physical area. This is acceptable for a reproducible regional workflow, but it must be considered when interpreting the results.

The final predictor set also limits the interpretation of the map. The model used geological predictors and spatial coordinates. The coordinate predictors improved the ability to learn broad spatial structure, but they also make the meaning of high scores less purely geological. A high-scoring cell may be high because of geological age and lithology, but it may also be high because it lies in a region with many recorded dinosaur occurrences or stronger database coverage. Thus the final map should not be interpreted as a map based only on geological information.

A related limitation is that several factors relevant for fossil discovery were not included directly. The workflow did not include field survey effort, land ownership, accessibility, vegetation cover, erosion, detailed outcrop exposure, or expert information for local formations. These factors can strongly affect whether fossils are found and recorded. Some of them may be partly reflected indirectly by spatial patterns or geological predictors, but they were not modeled as separate variables. This limits the ability of the model to separate fossil preservation potential from fossil discovery and recording processes.

The validation design is stronger than a random split, but it is still not the same as independent map validation. The southern test region provides evidence that the selected workflow can transfer to one spatially separate part of the study area. The spatial cross-validation folds also reduce the risk of overly optimistic results if nearby cells would be split randomly. However, both validation levels still use the same PBDB-derived target labels and the same general data sources. They evaluate performance within the available dataset and workflow, not whether the final map is correct in the field.

The final production map has an additional limitation. It was produced after model selection and held-out evaluation by fitting the selected workflow on all eligible modeled cells. This is appropriate for creating the final map, but it means that the production scores are not independent validation predictions. The independent performance result comes from the test region evaluation in Notebook 02, while the production map is the final fitted output of the selected workflow.

The robust high-potential background candidates also require careful interpretation. The selection is relatively conservative because cells must rank highly in both the production and diagnostic surfaces. However, they are still background-candidate cells, not confirmed fossil localities. Their closeness to retained positive cells shows that they are strongly connected to the existing fossil occurrence structure. This makes them useful as priorities for further inspection, but not as independent evidence for new fossil provinces.

Finally, the thesis does not include field validation. This is one of the most important practical limitations. The model can identify cells that resemble recorded occurrence cells under the selected predictors, but it cannot confirm fossils on the ground. Confirming whether a candidate cell contains fossils would require geological assessment from experts, more detailed local data, and ideally targeted fieldwork. The results should therefore be read as a reproducible and data-driven fossil potential ranking, not as a final discovery map.

## 5.5 Practical implications and future work

The main value of this workflow is its ability to use public fossil and geological data for a reproducible fossil potential ranking. The final map does not replace fieldwork or expert geological assessment, but it can help identify areas that may deserve closer inspection. This is useful because fossil localities are unevenly distributed, and known records alone do not show which unsampled or under-recorded areas may be similar to known occurrence cells.

The robust high-potential background candidates are the clearest practical output of the thesis. These cells do not contain retained PBDB target records, but they rank highly in both the production surface and the diagnostic surface. They can therefore be treated as model-based priorities for further inspection. However, they should not be presented as newly discovered fossil localities. Their value is that they narrow down the set of background-candidate cells to a smaller group that is high-ranked under the defined methodology.

In practice, such candidate areas would need to be checked with additional information before any field-based interpretation could be made. This could include more detailed geological maps, formation-level information, land-cover data, outcrop exposure, accessibility, land ownership, and expert knowledge of local stratigraphy. Combined with this information, the model results could become more useful for planning fieldwork or evaluating whether a specific area has realistic potential for fossil occurrences.

The workflow may also be useful as a reproducible screening tool. Because it uses public PBDB and Macrostrat data and a documented grid-based workflow, it can be inspected, repeated, and modified. This makes it possible to test how results change when the study area, target group, grid resolution, background definition, predictor set, or model family is changed. In this sense, the workflow is not only a fossil potential map, but also a framework for asking more specific follow-up questions.

One important direction for future work is the inclusion of additional predictors that describe fossil discovery conditions more directly. The final model used spatial and geological predictors, but it did not include variables such as land cover, slope, erosion, outcrop exposure, vegetation cover, road access, field-survey intensity, or publication and collection effort. These factors may help distinguish areas that are geologically suitable from areas that are also likely to expose fossils and be sampled. Adding such predictors could improve the interpretation of high scores, although each variable would need to be checked carefully for data quality and target leakage.

Another direction is to improve the geological representation. The current workflow uses centroid-based Macrostrat information and the first returned unit as the representation for a cell. Future work could use more detailed geological map polygons, multiple units per cell, information about surface exposure, or formation-specific geological attributes. This would reduce the simplification but it could make the model more useful for local interpretation.

A third direction is to test alternative spatial units and background strategies. The 0.1° grid was a practical choice for this thesis, but a different grid resolution or an equal-area grid could change the results. Background selection could also be varied. For example, future work could compare all eligible background-candidate cells with geologically restricted background sets or other background data. Such comparisons would help show how sensitive the fossil potential map is to the definition of the comparison group.

A fourth direction is stronger validation. The held-out southern test region and spatial cross-validation design provide useful evidence within the available dataset, but they do not validate the map in the field. Future studies could use independent fossil locality data, expert-reviewed candidate areas, or targeted field checks. A field-validation design would be especially valuable because it could test whether high-ranking background cells actually contain fossils.

Future work could also apply the workflow to different target groups or regions. The same general structure could be tested for other fossil groups, other parts of North America, or even other continents. These studies would still be broad and could test whether the open-data approach transfers to other regions with different fossil records and geological conditions. Alternatively, a more local version of the workflow could include more detailed predictors and expert knowledge.

Overall, the thesis shows that public fossil and geological data can be combined into a reproducible fossil potential modeling workflow. It is useful when the output is treated as a relative ranking and a guide for further investigation. The most important next step would be to connect this data-driven ranking with more detailed geological review and independent validation. This would allow future work to move from model-based fossil potential mapping toward stronger evidence about where fossils may actually be found.

# 6 Conclusion

## 6.1 Summary of the thesis contribution

This thesis developed and evaluated a reproducible spatial machine-learning workflow for mapping non-avian dinosaur fossil potential in the Western United States. The workflow combined public PBDB occurrence records with Macrostrat-derived geological information and transformed both data sources into a grid-based presence-background dataset. The final output was not interpreted as a map of confirmed fossil presence. Instead, it was interpreted as a relative fossil potential surface that ranks Macrostrat-supported grid cells according to their similarity to cells with recorded non-avian dinosaur occurrences.

The main contribution of the thesis is therefore methodological and interpretive. It shows how public fossil and geological data can be combined in a transparent workflow, how a presence-background modeling design can be used when true absence data are unavailable, and how spatial validation can be used instead of a random split to evaluate model performance more cautiously. The thesis also shows how final map outputs can be interpreted with additional checks, as demonstrated by the comparison between the production surface and the diagnostic surface.

The workflow does not replace paleontological expertise, geological field knowledge, or field validation. Instead, it provides an understandable and reproducible data-driven ranking of fossil potential. This makes it easier to check the assumptions behind the map, evaluate model performance, and identify high-ranking background-candidate cells that may deserve closer investigation.

## 6.2 Main findings

The first main finding is that PBDB and Macrostrat data can be integrated into a reproducible grid-based modeling dataset. The fixed 0.1° grid provided a common spatial unit for connecting occurrence records and geological information. The PBDB audit removed records outside the target scope, while the Macrostrat feature construction provided broad geological predictors such as age bounds, interval information, and lithology indicators. This created a consistent dataset for presence-background fossil potential modeling.

The second main finding is that the selected Random Forest workflow performed better than the no-skill reference under the chosen validation design. In spatial cross-validation within the development region, the model reached a mean Average Precision clearly above the no-skill baseline. It also ranked recorded positive cells much higher than would be expected from a random ranking in the held-out southern test region. This suggests that the selected spatial and geological predictors contain useful information for distinguishing recorded occurrence cells from background-candidate cells.

The third main finding is that spatial validation supports the selected workflow, but does not prove field accuracy. The held-out test region provided an important independent regional evaluation because it was not used during model selection. However, it was still one spatial region within the same dataset. The results therefore show that the workflow can transfer to this test region under the defined design, but they do not prove that the final map is accurate in the field.

The fourth main finding is that the model relied on both spatial and geological information. In the permutation importance analysis for the test region, longitude, Macrostrat top age, Macrostrat interval name, organic lithology, and latitude were the strongest contributors to the model's ranking performance. This confirms that geological age information was important, which is expected for a Mesozoic dinosaur fossil potential model. At the same time, the importance of longitude and latitude shows that the map is not only a result of geological information. It also reflects spatial structure, which may include geology, exposure, sampling history, and database coverage.

The fifth main finding is that the final fossil potential surface shows a clear spatial ranking across the evaluated grid cells. Higher scores occur mainly in structured bands and clusters, especially in parts of the interior and eastern study area. Cells without Macrostrat support were kept separate from low-scoring cells and did not receive fossil potential scores. This distinction is important because not-modeled cells are not the same as low-potential cells. They are areas where the model did not produce a score.

The production-diagnostic comparison showed that the broad ranking pattern of the final surface was stable, but not identical across scoring approaches. The production and diagnostic surfaces agreed strongly at the overall rank level, while the overlap among the top-5%-ranked cells was lower than for the top-10%-ranked cells. This means that the broader high-potential pattern is more stable under this comparison than the exact set of cells in the very highest-ranked group.

The final robust-candidate step identified background-candidate cells that ranked highly in both the production and diagnostic surfaces. Based on this methodology, these cells may be prioritized for further inspection. However, they should not be treated as confirmed fossil-bearing localities but as high-ranking cells under the selected workflow.

## 6.3 Limitations and outlook

The results must be interpreted within the limitations of the data and workflow. PBDB occurrence records represent documented fossil records, not a complete survey of all places where dinosaur fossils are present or absent. This limits how model performance and high scores can be interpreted. The model distinguishes recorded positive cells from cells without retained target records, but it does not distinguish true fossil-bearing cells from true fossil-free cells.

Macrostrat also provides a simplified geological representation. The workflow used centroid-based geological information and the first returned unit as the main geology representation for each grid cell. This made the analysis reproducible and manageable, but it does not capture all geological variation, local exposure, or formation-level detail within each cell. The 0.1° grid itself is also a simplification, because it combines local variation into one modeling unit.

Another important limitation is the use of coordinate predictors. Longitude and latitude improved the model's ability to learn broad spatial structure, but they also make the interpretation of high scores less direct. A high score may reflect geological context, but it may also reflect regional fossil record structure, sampling history, or database coverage. For this reason, the final map should not be read as a purely geological fossil potential map.

The thesis also did not include field validation. This is the most important practical limitation. The final map and robust candidates can help prioritize areas for further investigation, but they cannot confirm fossil presence. Field validation, expert geological review, and more detailed local data would be needed before specific candidate cells could support claims about actual fossil localities.

Future work could improve the workflow in several ways. Additional predictors may be added to describe fossil discovery conditions more directly, such as land cover, slope, erosion, outcrop exposure, vegetation, accessibility, and sampling effort. Geological representation could also be improved by using more detailed map polygons, multiple units per cell, formation-level information, or surface-exposure data. Alternative grid resolutions, equal-area grids, and different background strategies could be tested to examine how sensitive the results are to these methodological choices.

The most important future step would be to connect the model-based ranking with independent validation. This could include expert review of candidate areas, comparison with independent fossil locality data, or targeted field checks. Such validation could add practical evidence about where fossils may actually be found and would strengthen the interpretation of the model-based ranking.

Overall, the thesis shows that open fossil and geological data can be used to build a reproducible spatial machine-learning workflow for dinosaur fossil potential mapping. The resulting map should be understood as a careful relative ranking, not as a final discovery map. Used in this way, the workflow can support further investigation by showing where recorded fossil occurrences, geological context, and spatial structure point to higher relative fossil potential under the selected methodology.