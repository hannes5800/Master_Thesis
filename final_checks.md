# Checks to be done 
- README.md
- Updating Chapter 1 thesis structure section after compelting Chapter 4
- Renaming Figures so they include numbers for the thesis text
- Are research questions from chapter 1 answered? -> if not, reframing them?
- Adding last execution to each Notebook
- Typos and spelling error []
- Capitalizing major nouns + headers + family names
- Notebook 02: interpretation for plots
- Notebooks 02 + 03: Plot fonts same font as thesis (Arial)
- "gap_from_xxx" -> make it intuitiv if it is negative or positiv
- Highlighting that Fold 3 reports high values
- Notebook 02, 8.2: Not all possible combinations were tested -> explain why!
- Notebook 02: Checkpoint directories + directories in general are not defined in the beginning -> change that?
- Renaming variables?
- Check whether certain functions/functionalities can be modularized (outsourced to the modules)
- Adding comments to code
- Check files in src for coding "style" -> too structured at the moment
- Multiple citations in alphabetical order []
- Doubled citaion, e.g. (Kaur et al. 2024: x) after paragraph was already introduced with Kaur (2024) []
- Simple but academic wording []
- Notebook 02: "svg" set in the beginning []
- Notebook 02: apply set_aspect to figures []
- Notebook 03: "svg" set in the beginning []

- Chapter 3.1: cite a GIS/cartography source for geographic-coordinate grids not being equal-area []
- Chapter 3.2.1: foot note for PBDB URL used (maybe also for MAcrostrat in 3.2.2)



### 1. Freeze the analytical content

The first decision should be that the analysis is now frozen. The thesis uses fixed PBDB and Macrostrat snapshots, documented query dates, a fixed grid, fixed model selection, fixed validation design, and fixed final maps. Chapter 3 already frames the workflow around reproducible snapshots and saved metadata. 

So from now on, we should avoid changing notebooks, results, model choices, or figures unless we discover an actual error. Otherwise, small changes could create inconsistencies across Chapters 3–6.

### 2. Upload or assemble the full current thesis state

Before doing a final thesis-wide audit, I should see the **latest versions of all chapters**, because you have now made wording changes in Chapter 1, Chapter 4.6, Chapter 5, and Chapter 6 after the last uploads.

The next useful upload would be either:

```text
all current chapter files again
```

or, even better:

```text
one combined full-thesis markdown file
```

A combined file would make it easier to check flow, repetition, transitions, numbering, and terminology across the whole thesis.

### 3. Full thesis consistency audit

This should be the next major task. I would check:

```text
research questions ↔ Chapter 5 answers ↔ Chapter 6 conclusion
methodology ↔ results consistency
result numbers across chapters
table and figure numbering
terminology consistency
claims and limitations
citation and reference consistency
```

The research questions are clearly stated in Chapter 1.4, and Chapter 5 now answers them directly.   The final audit should make sure every answer in Chapter 5 is also reflected, but not repeated too heavily, in Chapter 6.

### 4. Terminology and claim-level check

This is especially important for this thesis. We must make sure the wording stays consistent everywhere:

```text
presence-background, not presence-absence
background-candidate cells, not confirmed absences
relative fossil potential, not true fossil probability
not-modeled cells, not low-potential cells
spatial validation, not field validation
robust candidates, not new fossil localities
predictive reliance, not causal importance
```

These distinctions are central in the thesis and appear across Chapters 2–6. For example, Chapter 2 states that background cells are not confirmed absences, and Chapter 4 says the final map is a relative ranking rather than a field-validated fossil-locality map.  

### 5. Table and figure audit

We need to check that every table and figure placeholder has the correct number, filename, and chapter reference.

Current likely structure:

```text
Figure 1: Study area
Table 1: Initial modeling dataset
Figure 2: Held-out spatial test region
Figure 3: Spatial CV folds
Table 2: Final modeling/evaluation sample
Table 3: Selected model and CV summary
Table 4: Held-out performance
Figure 4: AP against baseline
Table 5: Permutation importance
Figure 5: Permutation importance plot
Table 6: Production score distribution
Figure 6: Final map without occurrences
Figure 7: Final map with occurrences
Table 7: Production-diagnostic stability comparison
Figure 8: Production-diagnostic difference map
Table 8: Robust candidate summary
Figure 9: Robust candidate map
```

This should be checked against the final Word document later, because Word captions and cross-references can easily drift.

### 6. Reference and citation audit

After the text audit, the bibliography needs a separate pass. We should check that every in-text citation has a bibliography entry and every bibliography entry is actually used. This includes sources such as Foote and Miller, PBDB, Macrostrat, spatial validation papers, class-imbalance papers, and fossil-prediction studies.

This is also the point where we may need to verify bibliographic details if anything is missing or uncertain.

### 7. Decide on front matter and appendices

Before final formatting, we should check what the university requires. Possible items:

```text
abstract
keywords
acknowledgements
table of contents
list of figures
list of tables
abbreviations
appendix
code/data availability statement
declaration
```

The thesis already emphasizes reproducibility, so a short appendix or statement listing notebooks, data snapshots, and output folders may be useful. But this depends on formatting rules and page limits.

### 8. Final language pass

Only after the structure and consistency are correct should we do a final language pass. That pass should focus on:

```text
simple wording
removing repetition
fixing grammar
making transitions smoother
keeping cautious claims
keeping tone consistent
```

This should be done after the full-thesis audit, not before, because otherwise we may polish sentences that later need to be changed.

1. Table and figure numbering/caption audit.
2. Bibliography and citation audit.
3. Front matter / appendix / reproducibility statement decisions.
4. Final language pass.
5. Final Word formatting and cross-reference check.
6. Notebook cleanup/refactoring, only after the thesis text is stable.

1. Abstract
2. Preface with acknowledgments
3. Optional list of abbreviations later
4. Appendix/reproducibility statement after supervisor feedback