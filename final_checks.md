# Checks to be done 
- check all enumerates
- remove all comas at the end of tuple, list, dict etc.
- Notebook 02: Later in Section 9, when the permutation-importance checkpoint is prepared, remove the duplicate definition of development_data_signature; simply reuse the one established here. The held-out-data signature still has to be defined there because the held-out modeling inputs are intentionally not prepared until after model selection. Currently both signatures are defined together much later. -> Result from Section 8 Intro
- All text in thesis black -> cgeck for red marked text
- Mention query_macrostrat_lithology_definitions.py in thesis
- Clean scr and scripts files
- After completing Chapter 4: updating Chapter 1 thesis structure section and wording
- Adding last execution to each Notebook
- Remove unneeded imports
- Typos and spelling error 
- Capitalizing major nouns + headers + family names
- Notebook 02: interpretation for plots
- Notebooks 02 + 03: Plot fonts same font as thesis (Arial)
- "gap_from_xxx" -> make it intuitiv if it is negative or positiv
- Highlighting that Fold 3 reports high values
- Renaming variables?
- Adding comments to code
- Check files in src for coding "style" -> too structured at the moment
- Multiple citations in alphabetical order 
- Doubled citaion, e.g. (Kaur et al. 2024: x) after paragraph was already introduced with Kaur (2024) []
- Simple but academic wording 
- Notebook 02: "svg" set in the beginning 
- Notebook 03: "svg" set in the beginning 
- Check Word document for `...` which was used in the markdown version -> done
- Remove unused abbreviations from abbreviations list
- Check Word + all files for background-candidate cells WITH hyphen

- describe/described that ; explain/s that ; showed ; states
- Check tempus form
- Chapter 1.6, paragraph 2: "...documented query parameters..." -> is this done?
Chapter 2 in general: check whether some things should be explained in footbotes (MaxEnt modeling, climate-enevelope,...)
- Chapter 2.1.4 -> remove last paragraph because sampling-related predictor are not used...?
- Chapter 2.1.5 -> last paragraph includes content related to spatial performance -> remove/update that?
- Chapter 3.1: cite a GIS/cartography source for geographic-coordinate grids not being equal-area []
- Chapter 3.4.1: Including why no broader group background was used.
- Chapter 3.2.1: foot note for PBDB URL used (maybe also for MAcrostrat in 3.2.2)
- Chapter 5: add interpretation for resutls from 4.2
- CHapter 5.3: add citations/references?
- Appendix -> if ALL images in text, still add them in appendix?
- Final language check: simple wording, removing repetition, fixing grammar, making transitions smoother, keeping cautious claims, keeping tone consistent
- All lists (figures, tables, abbreviations) complete?
- Remove from all documents: 
    - production -> done
    - diagnostic -> done
    - surface -> maybe not necessary
    - robust -> done
    - domain / modeling domain -> done
    - primary -> done
    - prediction
    - calibrated probabilities -> done
    - removing hyphen for fossil-xxx when it is not used as a adjective -> done
    - production-diagnostic comparison to map stability comparison
- fossil potential or fossil-potential -> other words with or without hyphen
- "...no only..." always before the verb...?

---

General:
- Structure: Notebook 01 has 22 headings, Notebook 02 has 70, and Notebook 03 has 36. Notebook 02 is clearly the most heavily structured, especially Sections 8 and 9. The 8.6.1/8.6.2 hierarchy is not inherently wrong, but some fourth-level headings are unnecessary. Notebook 01 has the opposite small inconsistency: Section 12 contains an unnumbered ### Selection of lithology features subsection. We should normalize this intentionally rather than force all three notebooks to have the same depth.

- Validation checks: your concern about raise ValueError(...) is justified. Notebook 01 contains 26 ValueError raises plus 13 assertions; Notebook 02 contains 302 ValueError raises; Notebook 03 contains 132. Many are valuable safeguards, but some sections clearly over-check information that was already established. For example, Notebook 02's final output-verification section alone contains a large number of repeated exact checks, and Notebook 03 has one handover-validation cell with 38 raises. We can reduce this substantially without weakening reproducibility.

- Redundant code: Notebook 02 contains several highly similar model-evaluation blocks between the initial and refinement stages. I do not want to refactor these automatically, because a large rewrite could create risk without changing the science, but we should decide whether some repetition can be safely reduced. Notebook 01 and Notebook 03 contain much less code duplication.

- Unused imports: at least two are clearly unnecessary already: numpy as np in Notebook 01 and spearmanr in Notebook 03.

- Thesis consistency: several notebook markdown references still use the old figure numbers from before the precision–recall figure was added. For example, Notebook 02 still calls the held-out map Figure 2 and the permutation-importance plot Figure 5, while they are now Figures 3 and 7. Notebook 03 still calls its maps Figures 6–9 instead of the finalized Figures 8–11. These definitely need correction.

- Terminology: Notebook 03 still repeatedly calls the final surface the “main surface” or “main model.” The finalized thesis consistently uses final surface/final map and comparison surface, so Notebook 03 should be aligned.

- One substantive reproducibility point in Notebook 02: the markdown after formal model selection says that additional exploratory Random Forest and HistGradientBoosting checks were conducted, but the actual code/results for those additional checks are not present in the notebook. Because the thesis also mentions those checks, we need to decide later whether to include their implementation/results or change how they are documented. I would not leave a final notebook claiming a computational check that the notebook itself cannot reproduce.


- Potentially optional cells: I already see candidates we should evaluate rather than automatically keep—for example the ROC-curve figure in Notebook 02, which is not used in the thesis, and the top-ranked candidate preview in Notebook 03, which is useful for inspection but is not an official thesis result. We will decide based on whether they add genuine audit/interpretive value.

---
I need your help with a task that's very crucial and must be done thoroughly. I am a Data Science master's degree student and am currently working on my final thesis. The official topic is "A Spatial Machine Learning Approach to Dinosaur Fossil Potential Mapping in the Western United States". I am mainly done with the entire work, as the thesis text is already written. and the entire text and the results are mainly based on code in three Jupyter Notebooks. However, the raw data was gathered via scripts from the Paleobiology Databse and Macrostrat. These files are in a scripts folder, together with other fundamental preparation files. The notebooks also use helper functions I defined, which are in a src folder. After completing the thesis test, I already revised it. I also already revised Notebook 01 and Notebook 02. I did all of this in another chat, that helped me to simplify the wording so the language is natural, simplify the code and remove unnecessary code parts, and generally revise everything so no mistakes remain in the end. Unfortunately the other chat is now too long to continue there, which is why I want to do the revision of Notebook 03 here with you. For doing this it is crucial that you really understand the entire thesis in full detail, and therefore I would like to upload all files you need to see first. Below I already added you the structure of my repository, so you already have a first impression of how the codebase is structured:
- `data/` contains saved raw data snapshots, intermediate data, and processed modeling files.
- `experiments/` contains saved model-comparison, validation, and selected-workflow outputs generated during the modeling workflow.
- `notebooks/` contains the main analysis notebooks.
- `reports/` contains contains tables and figures generated by the workflow (except Table 1, which was created manually).
- `scripts/` contains scripts for raw data acquisition, getting Macrostrat lithology definitions, and grid construction.
- `src/` contains helper modules used by the scripts and notebooks.
- `requirements.txt` lists the Python package dependencies required to run the workflow.

These are the folders that will be submitted with the thesis in the end, and some of these have more subfolders, which is also visible in the notebooks. There is also a "Chapters" folder at the moment that contains the full thesis as a markdown file, but this folder will not be part of the submission. First, I want you to understand the entire setup, and then I want you to tell me which files you need to see. It is crucial that you understand the entire thesis in detail, even though our main task will mainly be revisiing Notebook 03.

##
with open(MAPPING_METADATA_PATH, "r", encoding="utf-8") as metadata_file:
    reloaded_metadata = json.load(metadata_file)

with open(OUTPUT_MANIFEST_PATH, "r", encoding="utf-8") as manifest_file:
    reloaded_manifest = json.load(manifest_file)

##
Okay good, so here are the points:
1. The first aspect is the general structure and the sections of Notebook 03. As you probably realized, all notebooks are structured in sections, and I want to check whether the current structure is good or whether something should be changed. Overall I think it is already good, but maybe there things that must be adapted. If we do any changes related to the structure, it is of course important that we also consider if this may affect following sections.
2. Overall, I want to make the wording as simple and natural as possbile, and also check the entire notebook for repetitions. As you may have already realized, the markdown cells contain many explanations and I want to remove unnecessary repetitions when they occur. Maybe some markdown cells can also be shortened without losing the main information.
3. What I said in point 1 about the markdown cells also applies to the code cells in some way, but I think here the focus is more that I want to check whether the code is simple but still efficient. You may have already seen that all notebooks contain a lot of raise ValueError checks, and I want to check whether all of these are really needed. Also, one main thing I already revised in the other two notebooks regarding these raise ValueError checks is that they should not use hardcoded numbers that related to the results because that would be kind of against the reproducibility approach.

WIth all of that being said, I still want to highlight that I do not want to rewrite the entire notebook and if something just need small updates or does not even need to be changed at all, I want to keep it as it is. So the approach should be to really to revisions that make sense but not change anything that doesn't really need to be changed. I also want to to do everything step by step, so maybe section by section if this makes sense. If you have any more recommendations or questions, we should discuss these first because I want the main aspects to be clear before we start the revision. I also want you to be critical where appropriate, meaning that you should not just confirm my opinion the entire time, but if you think there is a good reason why something should be done in a different way I proposed, we should always discuss that.