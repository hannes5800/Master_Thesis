# API feasibility check notes

These notes summarize a preliminary PBDB/Macrostrat feasibility check. The outputs are temporary feasibility outputs, not the final thesis data snapshot.

## Purpose

The check adapts the earlier proposal-stage feasibility script to the current thesis setup. It tests whether the intended PBDB/Macrostrat workflow is technically feasible before final data acquisition.

## PBDB query

- Endpoint: `https://paleobiodb.org/data1.2/occs/list.json`
- Target query: `Dinosauria^Aves`
- Interval: `Mesozoic`
- Bounding box: Western USA (`lngmin=-125`, `lngmax=-102`, `latmin=33`, `latmax=49`)
- Output options: `coords,classext,ident,loc,time,strat,lith,env,ref,coll`
- Returned occurrence rows: 5,062
- Occurrences inside grid: 5,059
- Positive grid cells: 871
- Loose background cells: 35,929
- Positive cell rate: approximately 2.37%

## Macrostrat check

- Sampled grid cells queried: 100
- Positive cells queried: 50
- Background cells queried: 50
- Status counts: 99 `ok`, 1 `no_records`

## Geologic age ranges used for Macrostrat flags

The operational age ranges used for Macrostrat overlap flags are based on the International Chronostratigraphic Chart v2024/12:

- Mesozoic: 66.0–251.902 Ma
- Cretaceous: 66.0–143.1 Ma
- Jurassic: 143.1–201.4 Ma
- Triassic: 201.4–251.902 Ma

These ranges are used only for Macrostrat overlap flags in the feasibility check. The PBDB query itself uses the named interval `Mesozoic`.

## Important observations

- The PBDB query returned records successfully.
- Grid-label construction worked with the 0.1° Western USA grid.
- Macrostrat point queries worked for the sampled cells.
- Positive cells showed stronger Mesozoic and sedimentary signal than sampled background cells, which is a useful feasibility indication.
- The query result still requires a taxonomic audit before final data acquisition.

## Taxonomic audit issue

A separate diagnostic found 22 suspect rows containing terms such as `Aves`, `Hesperornithiformes`, or `Ichthyornithes`.

Some of these rows are clearly avian-related taxa, including `Hesperornis`, `Ichthyornis`, `Brodavis`, `Potamornis`, and `Hesperornithiformes`. Other rows appear to be non-avian dinosaurs caught by broad text matching.

This means the final PBDB target workflow should include a documented taxonomic audit/filter step rather than relying blindly on the API exclusion syntax alone.

## Items to verify before final data acquisition

- Confirm the official PBDB API documentation for exact endpoint parameters and temporal filtering behavior.
- Confirm and document the final PBDB taxonomic filtering logic for Mesozoic non-avian dinosaurs.
- Inspect returned PBDB taxonomy fields for avian records, trace fossils, uncertain identifications, and missing coordinates.
- Confirm the current Macrostrat endpoint and response fields used for point queries.
- Decide whether centroid querying is sufficient or whether polygon/multiple-unit logic is needed.
- Decide which Macrostrat fields will become final predictors and which fields are too sparse or difficult to parse.
- Archive final raw API responses and metadata separately from this feasibility output.
