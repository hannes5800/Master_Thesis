# Checks to be done 
- After completing Chapter 4: updating Chapter 1 thesis structure section and wording
- Adding last execution to each Notebook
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
- Notebook 02: apply set_aspect to figures 
- Notebook 03: "svg" set in the beginning 
- Check Word document for `...` which was used in the markdown version
- Check Word + all files for background-candidate cells WITH hyphen

- describe/described that ; explain/s that ; showed ; states
- Check temus form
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

This should be done after the full-thesis audit, not before, because otherwise we may polish sentences that later need to be changed.

1. Table and figure numbering/caption audit.
2. Bibliography and citation audit.
3. Front matter / appendix / reproducibility statement decisions.
4. Final language pass.
5. Final Word formatting and cross-reference check.
6. Notebook cleanup/refactoring, only after the thesis text is stable.
---
1. Assemble the full Word document.
2. Insert figures and tables with captions.
3. Add the abbreviation list.
4. Add the reproducibility appendix.
5. Build the final formatted reference list.
6. Update TOC, list of figures, and list of tables.
7. Do the notebook ValueError/refactoring cleanup.
8. Re-run notebooks and confirm outputs did not change.
9. Final language, formatting, and consistency pass.

Okay I can show you everything but before upload the documents I want to mention a few very important aspects:
1. The notebooks use some helper functions that I defined and I did put them in modules in a separate src folder. This was just for convenience and as I'm not discussing these helper finctions and modules in my thesis, this may not be relevant for revising the text, but if you still need to seem them, please let me know.

2. Initially the notebooks contained some words or phrases that I didn't like. I therefore updated the wording already but the thesis still contains some of the initial wording. Here are the changes I made in the notebooks, further possible refinements are placed in parentheses:
- replace/avoid word "production" (e.g. production surface), use "final" or "main" instead (e.g. final map)
- remove word "diagnostic" (e.g. diagnostic surface), use "comparison" instead (e.g. comparison surface)
- remove the word "robust", so just use "high-potential"
- replace "calibrated probabilities" by "real probabilities"
- removing hyphen for "fossil-..." when the word is not used as a adjective 
- "production-diagnostic comparison" to "stability comparison"
- "fossil-potential" to fossil potential (maybe other nouns without hyphen as well for consistency)
- (check that the word "prediction" is used carefully)
- ("surface" -> currently still used to avoid reusing "map" always but not sure if "surface" is too abstract)

It could also be the case that I missed something when I revised the notebooks, so if you discover anything, please let me know. For the remaining thesis text revision, I also want to adapt these revisions. Also, if you find ay wording in the notebook that you don't understand or don't know what it means, please let me know. 

3. I also would like to make a final overall revision for the notebooks, especially to simplify the wording, remove repetitions, and of course to revise any hard errors or mistake. But the question is when we should do that. Should we do it after we completely finished the thesis text revision or should we do everything in parallel?

Finally, I want to mention that it is crucial that you inspect all files very thoroughly as these files are the basis for the remaining thesis text. So plese take your time to understand everything.