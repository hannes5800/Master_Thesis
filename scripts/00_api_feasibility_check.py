"""
API feasibility check for dinosaur fossil-potential thesis
---------------------------------------------------------

Purpose:
  Early risk-reduction check for the planned PBDB + Macrostrat workflow.
  This is not the final data acquisition script.

What it checks:
  - PBDB target query for Mesozoic non-avian dinosaurs using Dinosauria^Aves.
  - Western USA bounding-box filtering.
  - 0.1 degree grid construction and preliminary positive/background labels.
  - Returned PBDB fields and simple taxonomic/temporal summaries.
  - Macrostrat point-query feasibility for sampled positive/background cells.
  - Returned Macrostrat fields, missing/no-record cases, and simple geology flags.

Default run:
  python scripts/00_api_feasibility_check.py

Example with larger Macrostrat sample:
  python scripts/00_api_feasibility_check.py --macrostrat-sample-positive 150 --macrostrat-sample-background 150

Example with broad Dinosauria comparison:
  python scripts/00_api_feasibility_check.py --compare-broad-dinosauria

Notes:
  - The default PBDB target is base_name=Dinosauria^Aves.
  - This script saves temporary feasibility outputs under outputs/api_feasibility/.
  - Do not treat these outputs as the final thesis data snapshot.
  - Before final data acquisition, verify official PBDB and Macrostrat documentation again.
"""

from __future__ import annotations

import argparse
import json
import math
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import requests


PBDB_OCCS_URL = "https://paleobiodb.org/data1.2/occs/list.json"
MACROSTRAT_MAP_URL = "https://macrostrat.org/api/v2/geologic_units/map"

# Working thesis setup
DEFAULT_BASE_NAME = "Dinosauria^Aves"
DEFAULT_INTERVAL = "Mesozoic"
DEFAULT_BBOX = (-125.0, -102.0, 33.0, 49.0)  # lngmin, lngmax, latmin, latmax
DEFAULT_GRID_RESOLUTION = 0.1
RANDOM_SEED = 42

# Ages in Ma, represented as (younger boundary, older boundary)
# Values based on numbers by the International Commission on Stratigraphy (https://stratigraphy.org/)
MESOZOIC = (66.0, 251.902)
CRETACEOUS = (66.0, 143.1)
JURASSIC = (143.1, 201.4)
TRIASSIC = (201.4, 251.902)

SEDIMENTARY_TERMS = [
    "sandstone", "shale", "mudstone", "siltstone", "limestone",
    "conglomerate", "clay", "claystone", "marl", "dolomite", "chalk",
    "coal", "silt", "sand", "gravel", "alluvium", "fluvial", "lacustrine",
]

PBDB_SHOW = "coords,classext,ident,loc,time,strat,lith,env,ref,coll"


def now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, default=str)


def prepared_url(url: str, params: dict[str, Any]) -> str:
    req = requests.Request("GET", url, params=params)
    return req.prepare().url or url


def fetch_json(url: str, params: dict[str, Any], timeout: int) -> dict[str, Any]:
    response = requests.get(url, params=params, timeout=timeout)
    response.raise_for_status()
    return response.json()


def fetch_pbdb_occurrences(
    base_name: str,
    interval: str,
    bbox: tuple[float, float, float, float],
    timeout: int = 120,
    time_rule: str | None = None,
) -> tuple[pd.DataFrame, dict[str, Any], dict[str, Any]]:
    """Fetch PBDB occurrences and return dataframe, metadata, and raw JSON.

    bbox = (lngmin, lngmax, latmin, latmax)
    """
    lngmin, lngmax, latmin, latmax = bbox
    params: dict[str, Any] = {
        "base_name": base_name,
        "interval": interval,
        "lngmin": lngmin,
        "lngmax": lngmax,
        "latmin": latmin,
        "latmax": latmax,
        "show": PBDB_SHOW,
        "vocab": "pbdb",
        "limit": "all",
    }

    # Keep unset by default until final documentation review confirms the desired rule.
    if time_rule:
        params["timerule"] = time_rule

    url = prepared_url(PBDB_OCCS_URL, params)
    raw = fetch_json(PBDB_OCCS_URL, params=params, timeout=timeout)
    records = raw.get("records", [])
    df = pd.DataFrame(records)

    metadata = {
        "source": "PBDB",
        "endpoint": PBDB_OCCS_URL,
        "request_url": url,
        "parameters": params,
        "retrieved_at_utc": now_utc_iso(),
        "n_records": int(len(records)),
        "raw_top_level_keys": list(raw.keys()) if isinstance(raw, dict) else [],
    }
    return df, metadata, raw


def find_lat_lon_columns(df: pd.DataFrame) -> tuple[str, str]:
    lat_candidates = ["lat", "latitude", "LAT"]
    lon_candidates = ["lng", "lon", "longitude", "LNG", "LON"]

    lat_col = next((c for c in lat_candidates if c in df.columns), None)
    lon_col = next((c for c in lon_candidates if c in df.columns), None)

    if lat_col is None or lon_col is None:
        raise ValueError(
            "Could not find latitude/longitude columns. "
            f"Available columns: {list(df.columns)[:100]}"
        )

    return lat_col, lon_col


def _grid_index(values: pd.Series, origin: float, res: float) -> pd.Series:
    """Stable integer grid index.

    A small epsilon prevents boundary values from falling into the previous cell
    because of binary floating-point representation.
    """
    return np.floor(((values.astype(float) - origin) / res) + 1e-9).astype(int)


def add_grid_ids(
    df: pd.DataFrame,
    lat_col: str,
    lon_col: str,
    res: float,
    origin_lng: float,
    origin_lat: float,
) -> pd.DataFrame:
    out = df.copy()
    out[lat_col] = pd.to_numeric(out[lat_col], errors="coerce")
    out[lon_col] = pd.to_numeric(out[lon_col], errors="coerce")
    out = out.dropna(subset=[lat_col, lon_col]).copy()

    out["grid_i"] = _grid_index(out[lon_col], origin_lng, res)
    out["grid_j"] = _grid_index(out[lat_col], origin_lat, res)

    out["grid_lng_min"] = (origin_lng + out["grid_i"] * res).round(10)
    out["grid_lat_min"] = (origin_lat + out["grid_j"] * res).round(10)
    out["grid_lng_max"] = (out["grid_lng_min"] + res).round(10)
    out["grid_lat_max"] = (out["grid_lat_min"] + res).round(10)
    out["grid_lng_center"] = (out["grid_lng_min"] + res / 2).round(10)
    out["grid_lat_center"] = (out["grid_lat_min"] + res / 2).round(10)
    out["grid_id"] = out["grid_i"].astype(str) + "_" + out["grid_j"].astype(str)

    return out


def make_full_grid(bbox: tuple[float, float, float, float], res: float) -> pd.DataFrame:
    lngmin, lngmax, latmin, latmax = bbox

    n_lng = int(round((lngmax - lngmin) / res))
    n_lat = int(round((latmax - latmin) / res))

    rows = []
    for i in range(n_lng):
        lng = round(lngmin + i * res, 10)
        for j in range(n_lat):
            lat = round(latmin + j * res, 10)
            rows.append({
                "grid_i": i,
                "grid_j": j,
                "grid_lng_min": lng,
                "grid_lat_min": lat,
                "grid_lng_max": round(lng + res, 10),
                "grid_lat_max": round(lat + res, 10),
                "grid_lng_center": round(lng + res / 2, 10),
                "grid_lat_center": round(lat + res / 2, 10),
                "grid_id": f"{i}_{j}",
            })

    return pd.DataFrame(rows)


def count_taxonomy_text_matches(df: pd.DataFrame, pattern: str) -> int:
    tax_cols = [
        c for c in df.columns
        if any(term in c.lower()for term in ["taxon", "accepted", "name", "genus", "family", "order", "class", "phylum"])
    ]

    if not tax_cols:
        return 0

    text_values = df[tax_cols].fillna("").astype(str)
    combined = text_values.apply(lambda row: " ".join(row.tolist()), axis=1)

    return int(combined.str.contains(pattern, case=False, na=False, regex=False).sum())


def summarize_value_counts(df: pd.DataFrame, cols: list[str], n: int = 10) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for col in cols:
        if col in df.columns:
            out[f"top_{col}"] = df[col].value_counts(dropna=True).head(n).to_dict()
    return out


def summarize_pbdb_occurrences(df: pd.DataFrame) -> dict[str, Any]:
    summary: dict[str, Any] = {
        "n_occurrence_rows": int(len(df)),
        "columns": list(df.columns),
        "n_columns": int(len(df.columns)),
        "n_records_with_aves_text_in_taxonomy_columns": count_taxonomy_text_matches(df, "Aves"),
    }

    summary.update(summarize_value_counts(
        df,
        cols=[
            "accepted_name", "identified_name", "genus", "family", "order",
            "class", "phylum", "early_interval", "late_interval", "interval",
            "max_ma", "min_ma", "formation", "stratgroup", "member",
            "lithology1", "lithology2", "environment", "cc", "state"
        ],
        n=15,
    ))

    return summary


def macrostrat_point_query(
    lat: float,
    lng: float,
    scale: str = "medium",
    timeout: int = 30,
) -> tuple[dict[str, Any], dict[str, Any]]:
    params = {
        "lat": lat,
        "lng": lng,
        "scale": scale,
        "format": "json",
    }
    url = prepared_url(MACROSTRAT_MAP_URL, params)
    raw = fetch_json(MACROSTRAT_MAP_URL, params=params, timeout=timeout)
    metadata = {
        "source": "Macrostrat",
        "endpoint": MACROSTRAT_MAP_URL,
        "request_url": url,
        "parameters": params,
        "retrieved_at_utc": now_utc_iso(),
    }
    return raw, metadata


def extract_macrostrat_records(raw: dict[str, Any]) -> list[dict[str, Any]]:
    """Extract possible record dictionaries from several Macrostrat response shapes."""
    if not isinstance(raw, dict):
        return []

    if isinstance(raw.get("success"), dict):
        data = raw["success"].get("data")
        if isinstance(data, list):
            return data
        if isinstance(data, dict):
            return [data]

    data = raw.get("data")
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        return [data]

    features = raw.get("features")
    if isinstance(features, list):
        out = []
        for feature in features:
            if isinstance(feature, dict):
                props = feature.get("properties")
                out.append(props if isinstance(props, dict) else feature)
        return out

    return []


def age_interval_overlaps(t_age: Any, b_age: Any, interval: tuple[float, float]) -> bool | None:
    """Return whether a unit age interval overlaps a target interval.

    Ages are in Ma. Macrostrat commonly gives t_age as younger/top age and
    b_age as older/bottom age. interval = (young_age, old_age).
    """
    try:
        top = float(t_age)
        bottom = float(b_age)
    except (TypeError, ValueError):
        return None

    target_young, target_old = interval
    return bool(bottom >= target_young and top <= target_old)


def make_geology_flags(props: dict[str, Any]) -> dict[str, Any]:
    lith_text = " ".join(
        str(props.get(k, "") or "")
        for k in ["lith", "descrip", "comments", "name", "strat_name", "liths"]
    ).lower()

    interval_text = " ".join(
        str(props.get(k, "") or "")
        for k in ["best_int_name", "t_int_name", "b_int_name", "macro_units", "strat_names"]
    ).lower()

    out: dict[str, Any] = {}
    out["has_age_data"] = pd.notna(props.get("t_age")) and pd.notna(props.get("b_age"))
    out["age_overlaps_mesozoic"] = age_interval_overlaps(props.get("t_age"), props.get("b_age"), MESOZOIC)
    out["age_overlaps_cretaceous"] = age_interval_overlaps(props.get("t_age"), props.get("b_age"), CRETACEOUS)
    out["age_overlaps_jurassic"] = age_interval_overlaps(props.get("t_age"), props.get("b_age"), JURASSIC)
    out["age_overlaps_triassic"] = age_interval_overlaps(props.get("t_age"), props.get("b_age"), TRIASSIC)

    out["text_mentions_mesozoic"] = any(
        term in interval_text for term in ["mesozoic", "cretaceous", "jurassic", "triassic"]
    )
    out["text_mentions_cretaceous"] = "cretaceous" in interval_text
    out["text_mentions_jurassic"] = "jurassic" in interval_text
    out["text_mentions_triassic"] = "triassic" in interval_text
    out["text_mentions_sedimentary"] = any(term in lith_text for term in SEDIMENTARY_TERMS)

    out["text_contains_sandstone"] = "sandstone" in lith_text
    out["text_contains_shale"] = "shale" in lith_text
    out["text_contains_mudstone"] = "mudstone" in lith_text
    out["text_contains_limestone"] = "limestone" in lith_text
    out["text_contains_conglomerate"] = "conglomerate" in lith_text

    return out


def flatten_macrostrat_records(
    raw: dict[str, Any],
    grid_id: str,
    lat: float,
    lng: float,
    label: int,
    occurrence_count: int,
) -> list[dict[str, Any]]:
    records = extract_macrostrat_records(raw)
    rows: list[dict[str, Any]] = []

    if not records:
        return [{
            "grid_id": grid_id,
            "lat": lat,
            "lng": lng,
            "label": int(label),
            "target_occurrence_count": int(occurrence_count),
            "status": "no_records",
            "record_index": None,
        }]

    fields = [
        "map_id", "source_id", "name", "strat_name", "lith", "descrip", "comments",
        "macro_units", "strat_names", "liths", "t_int_id", "t_int_age", "t_int_name",
        "b_int_id", "b_int_age", "b_int_name", "color", "t_age", "b_age", "best_int_name",
        "unit_id", "col_id", "strat_name_id",
    ]

    for idx, rec in enumerate(records):
        props = rec.get("properties", rec) if isinstance(rec, dict) else {}
        props = props if isinstance(props, dict) else {}

        row = {
            "grid_id": grid_id,
            "lat": lat,
            "lng": lng,
            "label": int(label),
            "target_occurrence_count": int(occurrence_count),
            "status": "ok",
            "record_index": idx,
        }

        for field in fields:
            row[field] = props.get(field)

        row.update(make_geology_flags(props))
        rows.append(row)

    return rows


def sample_cells(dataset: pd.DataFrame, n_pos: int, n_bg: int, random_state: int = RANDOM_SEED) -> pd.DataFrame:
    parts = []
    pos = dataset[dataset["label"] == 1]
    bg = dataset[dataset["label"] == 0]

    if n_pos > 0 and len(pos) > 0:
        parts.append(pos.sample(n=min(n_pos, len(pos)), random_state=random_state))

    if n_bg > 0 and len(bg) > 0:
        parts.append(bg.sample(n=min(n_bg, len(bg)), random_state=random_state))

    if not parts:
        return pd.DataFrame(columns=dataset.columns)

    return pd.concat(parts, ignore_index=True)


def build_grid_label_table(
    occ: pd.DataFrame,
    bbox: tuple[float, float, float, float],
    res: float,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, dict[str, Any]]:
    lngmin, lngmax, latmin, latmax = bbox
    full_grid = make_full_grid(bbox, res)

    lat_col, lon_col = find_lat_lon_columns(occ)
    occ_grid = add_grid_ids(
        occ,
        lat_col=lat_col,
        lon_col=lon_col,
        res=res,
        origin_lng=lngmin,
        origin_lat=latmin,
    )

    max_i = int(round((lngmax - lngmin) / res))
    max_j = int(round((latmax - latmin) / res))

    inside = (
        (occ_grid["grid_i"] >= 0) & (occ_grid["grid_i"] < max_i) &
        (occ_grid["grid_j"] >= 0) & (occ_grid["grid_j"] < max_j)
    )

    occ_grid["inside_grid"] = inside
    occ_grid_inside = occ_grid[inside].copy()

    cell_counts = (
        occ_grid_inside.groupby("grid_id")
        .size()
        .reset_index(name="target_occurrence_count")
    )

    dataset = full_grid.merge(cell_counts, on="grid_id", how="left")
    dataset["target_occurrence_count"] = dataset["target_occurrence_count"].fillna(0).astype(int)
    dataset["label"] = (dataset["target_occurrence_count"] > 0).astype(int)

    grid_summary = {
        "lat_column": lat_col,
        "lon_column": lon_col,
        "n_full_grid_cells": int(len(full_grid)),
        "n_occurrences_with_coordinates": int(len(occ_grid)),
        "n_occurrences_inside_grid": int(inside.sum()),
        "n_occurrences_outside_grid": int((~inside).sum()),
        "n_positive_grid_cells": int(dataset["label"].sum()),
        "n_background_cells_loose": int((dataset["label"] == 0).sum()),
        "positive_cell_rate": float(dataset["label"].mean()),
    }

    return full_grid, occ_grid, dataset, grid_summary


def summarize_macrostrat(
    macro: pd.DataFrame,
    query_cells: pd.DataFrame,
) -> dict[str, Any]:
    summary: dict[str, Any] = {
        "n_cells_queried": int(query_cells["grid_id"].nunique()) if not query_cells.empty else 0,
        "n_positive_cells_queried": int((query_cells["label"] == 1).sum()) if "label" in query_cells else 0,
        "n_background_cells_queried": int((query_cells["label"] == 0).sum()) if "label" in query_cells else 0,
        "n_macrostrat_rows": int(len(macro)),
        "columns": list(macro.columns),
    }

    if "status" in macro.columns:
        summary["status_counts"] = macro["status"].value_counts(dropna=False).to_dict()

    if not macro.empty and "grid_id" in macro.columns:
        first_units = (
            macro.sort_values(["grid_id", "record_index"], na_position="last")
            .drop_duplicates("grid_id", keep="first")
            .copy()
        )
    else:
        first_units = pd.DataFrame()

    if not first_units.empty:
        summary["first_unit_counts"] = {}
        for col in [
            "lith", "best_int_name", "t_int_name", "b_int_name", "strat_name", "name",
            "age_overlaps_mesozoic", "age_overlaps_cretaceous",
            "age_overlaps_jurassic", "age_overlaps_triassic", "text_mentions_sedimentary",
        ]:
            if col in first_units.columns:
                summary["first_unit_counts"][col] = (
                    first_units[col].value_counts(dropna=False).head(20).to_dict()
                )

        if "label" in first_units.columns:
            by_label: dict[str, Any] = {}
            for label_value, group in first_units.groupby("label"):
                label_key = "positive" if int(label_value) == 1 else "background"
                by_label[label_key] = {"n_cells": int(len(group))}
                for flag in [
                    "age_overlaps_mesozoic", "age_overlaps_cretaceous",
                    "age_overlaps_jurassic", "age_overlaps_triassic", "text_mentions_sedimentary",
                ]:
                    if flag in group.columns:
                        series = pd.Series(group[flag]).dropna()
                        by_label[label_key][f"{flag}_mean"] = (
                            float(series.astype(float).mean()) if len(series) else None
                        )
            summary["first_unit_flag_rates_by_label"] = by_label

    return summary


def make_notes(summary: dict[str, Any]) -> str:
    lines = [
        "# API feasibility check notes",
        "",
        "This file was generated by scripts/00_api_feasibility_check.py.",
        "The outputs are temporary feasibility outputs, not the final thesis data snapshot.",
        "",
        "## PBDB",
        f"- Target query: `{summary.get('pbdb_query', {}).get('parameters', {}).get('base_name')}`.",
        f"- Interval: `{summary.get('pbdb_query', {}).get('parameters', {}).get('interval')}`.",
        f"- PBDB occurrence rows: {summary.get('pbdb_occurrences', {}).get('n_occurrence_rows')}.",
        f"- Positive grid cells: {summary.get('grid', {}).get('n_positive_grid_cells')}.",
        f"- Loose background cells: {summary.get('grid', {}).get('n_background_cells_loose')}.",
        f"- Positive cell rate: {summary.get('grid', {}).get('positive_cell_rate')}.",
        "",
        "## Macrostrat",
        f"- Cells queried: {summary.get('macrostrat', {}).get('n_cells_queried')}.",
        f"- Status counts: {summary.get('macrostrat', {}).get('status_counts')}.",
        "",
        "## Items to verify before final data acquisition",
        "- Confirm the official PBDB API documentation for exact endpoint parameters and any temporal filtering rule.",
        "- Confirm that `Dinosauria^Aves` behaves as expected for the final target group.",
        "- Inspect returned PBDB taxonomy fields for possible avian records, trace fossils, uncertain identifications, and missing coordinates.",
        "- Confirm the current Macrostrat endpoint and response fields used for point queries.",
        "- Decide whether centroid querying is sufficient or whether polygon / multiple-unit logic is needed.",
        "- Decide which Macrostrat fields will become final predictors and which fields are too sparse or difficult to parse.",
        "- Archive final raw API responses and metadata separately from this feasibility output.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Targeted PBDB + Macrostrat API feasibility check.")

    parser.add_argument("--base-name", default=DEFAULT_BASE_NAME)
    parser.add_argument("--interval", default=DEFAULT_INTERVAL)
    parser.add_argument("--lngmin", type=float, default=DEFAULT_BBOX[0])
    parser.add_argument("--lngmax", type=float, default=DEFAULT_BBOX[1])
    parser.add_argument("--latmin", type=float, default=DEFAULT_BBOX[2])
    parser.add_argument("--latmax", type=float, default=DEFAULT_BBOX[3])
    parser.add_argument("--res", type=float, default=DEFAULT_GRID_RESOLUTION)

    parser.add_argument("--pbdb-time-rule", default=None, help="Optional PBDB timerule parameter. Leave unset unless verified.")
    parser.add_argument("--compare-broad-dinosauria", action="store_true")

    parser.add_argument("--macrostrat-sample-positive", type=int, default=50)
    parser.add_argument("--macrostrat-sample-background", type=int, default=50)
    parser.add_argument("--macrostrat-scale", default="medium", choices=["tiny", "small", "medium", "large"])
    parser.add_argument("--sleep", type=float, default=0.2, help="Seconds to sleep between Macrostrat requests.")

    parser.add_argument("--outdir", default="outputs/api_feasibility")
    parser.add_argument("--save-raw-pbdb-json", action="store_true", help="Save full raw PBDB JSON response.")

    args = parser.parse_args()

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    bbox = (args.lngmin, args.lngmax, args.latmin, args.latmax)

    run_metadata = {
        "script": "scripts/00_api_feasibility_check.py",
        "run_started_at_utc": now_utc_iso(),
        "purpose": "Targeted feasibility check; not final data acquisition.",
        "bbox": {
            "lngmin": args.lngmin,
            "lngmax": args.lngmax,
            "latmin": args.latmin,
            "latmax": args.latmax,
        },
        "grid_resolution_degrees": args.res,
        "random_seed": RANDOM_SEED,
    }

    print("Fetching PBDB target occurrences...")
    occ, pbdb_metadata, raw_pbdb = fetch_pbdb_occurrences(
        base_name=args.base_name,
        interval=args.interval,
        bbox=bbox,
        timeout=120,
        time_rule=args.pbdb_time_rule,
    )
    print(f"PBDB target rows: {len(occ):,}")

    occ.to_csv(outdir / "pbdb_target_occurrences.csv", index=False)
    write_json(outdir / "pbdb_target_query_metadata.json", pbdb_metadata)

    if args.save_raw_pbdb_json:
        write_json(outdir / "pbdb_target_raw_response.json", raw_pbdb)

    pbdb_summary = summarize_pbdb_occurrences(occ)

    broad_summary: dict[str, Any] | None = None
    if args.compare_broad_dinosauria:
        print("Fetching broad Dinosauria comparison query...")
        broad, broad_metadata, _ = fetch_pbdb_occurrences(
            base_name="Dinosauria",
            interval=args.interval,
            bbox=bbox,
            timeout=120,
            time_rule=args.pbdb_time_rule,
        )
        broad.to_csv(outdir / "pbdb_broad_dinosauria_comparison.csv", index=False)
        write_json(outdir / "pbdb_broad_dinosauria_query_metadata.json", broad_metadata)
        broad_summary = summarize_pbdb_occurrences(broad)
        broad_summary["difference_broad_minus_target_rows"] = int(len(broad) - len(occ))
        print(f"PBDB broad Dinosauria rows: {len(broad):,}")

    print("Building preliminary grid labels...")
    full_grid, occ_grid, dataset, grid_summary = build_grid_label_table(occ, bbox=bbox, res=args.res)

    full_grid.to_csv(outdir / "full_grid_precheck.csv", index=False)
    occ_grid.to_csv(outdir / "pbdb_target_occurrences_with_grid.csv", index=False)
    dataset.to_csv(outdir / "grid_label_precheck.csv", index=False)

    print("Sampling cells for Macrostrat point queries...")
    query_cells = sample_cells(
        dataset,
        n_pos=args.macrostrat_sample_positive,
        n_bg=args.macrostrat_sample_background,
        random_state=RANDOM_SEED,
    )
    query_cells.to_csv(outdir / "macrostrat_query_cells.csv", index=False)

    macro_rows: list[dict[str, Any]] = []
    raw_examples: dict[str, Any] = {}
    macro_request_metadata: list[dict[str, Any]] = []

    print(f"Querying Macrostrat for {len(query_cells)} sampled cells...")
    for _, row in query_cells.iterrows():
        lat = float(row["grid_lat_center"])
        lng = float(row["grid_lng_center"])
        grid_id = str(row["grid_id"])

        try:
            raw, metadata = macrostrat_point_query(
                lat=lat,
                lng=lng,
                scale=args.macrostrat_scale,
                timeout=30,
            )
            metadata["grid_id"] = grid_id
            macro_request_metadata.append(metadata)

            if len(raw_examples) < 10:
                raw_examples[grid_id] = raw

            rows = flatten_macrostrat_records(
                raw=raw,
                grid_id=grid_id,
                lat=lat,
                lng=lng,
                label=int(row["label"]),
                occurrence_count=int(row["target_occurrence_count"]),
            )

        except Exception as exc:
            rows = [{
                "grid_id": grid_id,
                "lat": lat,
                "lng": lng,
                "label": int(row["label"]),
                "target_occurrence_count": int(row["target_occurrence_count"]),
                "status": "error",
                "error": str(exc),
                "record_index": None,
            }]

        macro_rows.extend(rows)

        if args.sleep > 0:
            time.sleep(args.sleep)

    macro = pd.DataFrame(macro_rows)
    macro.to_csv(outdir / "macrostrat_sample_records.csv", index=False)

    if not macro.empty and "grid_id" in macro.columns:
        first_units = (
            macro.sort_values(["grid_id", "record_index"], na_position="last")
            .drop_duplicates("grid_id", keep="first")
            .copy()
        )
        first_units.to_csv(outdir / "macrostrat_first_unit_by_cell.csv", index=False)

    write_json(outdir / "macrostrat_raw_examples.json", raw_examples)
    write_json(outdir / "macrostrat_request_metadata_examples.json", macro_request_metadata[:20])

    macro_summary = summarize_macrostrat(macro, query_cells)

    final_summary: dict[str, Any] = {
        "run": run_metadata,
        "pbdb_query": pbdb_metadata,
        "pbdb_occurrences": pbdb_summary,
        "pbdb_broad_dinosauria_comparison": broad_summary,
        "grid": grid_summary,
        "macrostrat": macro_summary,
        "run_finished_at_utc": now_utc_iso(),
    }

    write_json(outdir / "api_feasibility_summary.json", final_summary)

    notes = make_notes(final_summary)
    (outdir / "api_feasibility_notes.md").write_text(notes, encoding="utf-8")

    print("\nSummary:")
    compact = {
        "target_pbdb_rows": pbdb_summary["n_occurrence_rows"],
        "aves_text_records_in_target_taxonomy_columns": pbdb_summary["n_records_with_aves_text_in_taxonomy_columns"],
        "n_full_grid_cells": grid_summary["n_full_grid_cells"],
        "n_occurrences_inside_grid": grid_summary["n_occurrences_inside_grid"],
        "n_occurrences_outside_grid": grid_summary["n_occurrences_outside_grid"],
        "n_positive_grid_cells": grid_summary["n_positive_grid_cells"],
        "positive_cell_rate": grid_summary["positive_cell_rate"],
        "macrostrat_cells_queried": macro_summary["n_cells_queried"],
        "macrostrat_status_counts": macro_summary.get("status_counts", {}),
    }
    print(json.dumps(compact, indent=2, default=str))

    print(f"\nWrote temporary feasibility outputs to: {outdir.resolve()}")
    print("Key files:")
    print("  - api_feasibility_summary.json")
    print("  - api_feasibility_notes.md")
    print("  - pbdb_target_query_metadata.json")
    print("  - pbdb_target_occurrences.csv")
    print("  - grid_label_precheck.csv")
    print("  - macrostrat_sample_records.csv")
    print("  - macrostrat_first_unit_by_cell.csv")


if __name__ == "__main__":
    main()
