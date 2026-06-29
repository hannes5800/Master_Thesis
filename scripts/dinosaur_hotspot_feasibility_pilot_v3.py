"""
Dinosaur fossil hotspot feasibility pilot v3
--------------------------------------------
Changes vs v2:
  - Uses integer grid indices (grid_i/grid_j) as merge keys.
  - This avoids floating-point merge failures at resolutions such as 0.1 degrees.
  - Macrostrat extraction is unchanged: it queries centroid points for sampled cells.

Run examples:
  python dinosaur_hotspot_feasibility_pilot_v3.py --res 0.1 --macrostrat-sample-positive 200 --macrostrat-sample-background 200 --outdir dinosaur_pilot_output_v3_res010
  python dinosaur_hotspot_feasibility_pilot_v3.py --res 0.25 --outdir dinosaur_pilot_output_v3_res025
"""

from __future__ import annotations

import argparse
import json
import math
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import pandas as pd
import requests

PBDB_OCCS_URL = "https://paleobiodb.org/data1.2/occs/list.json"
MACROSTRAT_MAP_URL = "https://macrostrat.org/api/v2/geologic_units/map"

MESOZOIC = (66.0, 252.17)
CRETACEOUS = (66.0, 145.0)
JURASSIC = (145.0, 201.3)
TRIASSIC = (201.3, 252.17)
SEDIMENTARY_TERMS = [
    "sandstone", "shale", "mudstone", "siltstone", "limestone",
    "conglomerate", "clay", "claystone", "marl", "dolomite", "chalk",
    "coal", "silt", "sand", "gravel", "alluvium", "fluvial", "lacustrine",
]


def fetch_pbdb_occurrences(
    base_name: str,
    interval: str,
    bbox: Tuple[float, float, float, float],
    limit: str = "all",
    timeout: int = 120,
) -> pd.DataFrame:
    """Fetch PBDB occurrences and return records as a DataFrame.

    bbox = (lngmin, lngmax, latmin, latmax)
    """
    lngmin, lngmax, latmin, latmax = bbox
    params = {
        "base_name": base_name,
        "interval": interval,
        "lngmin": lngmin,
        "lngmax": lngmax,
        "latmin": latmin,
        "latmax": latmax,
        "show": "coords,classext,ident,loc,time,strat,lith,env",
        "vocab": "pbdb",
        "limit": limit,
    }
    r = requests.get(PBDB_OCCS_URL, params=params, timeout=timeout)
    r.raise_for_status()
    data = r.json()
    records = data.get("records", [])
    return pd.DataFrame(records)


def find_lat_lon_columns(df: pd.DataFrame) -> Tuple[str, str]:
    lat_candidates = ["lat", "latitude", "LAT"]
    lon_candidates = ["lng", "lon", "longitude", "LNG", "LON"]
    lat_col = next((c for c in lat_candidates if c in df.columns), None)
    lon_col = next((c for c in lon_candidates if c in df.columns), None)
    if lat_col is None or lon_col is None:
        raise ValueError(f"Could not find lat/lon columns. Available columns: {list(df.columns)[:80]}")
    return lat_col, lon_col


def _grid_index(values: pd.Series, origin: float, res: float) -> pd.Series:
    """Stable integer grid index.

    The small epsilon prevents boundary values such as -129.9 from falling into the
    previous cell because of binary floating-point representation.
    """
    return np.floor(((values.astype(float) - origin) / res) + 1e-9).astype(int)


def add_grid_ids(
    df: pd.DataFrame,
    lat_col: str,
    lon_col: str,
    res: float,
    origin_lng: Optional[float] = None,
    origin_lat: Optional[float] = None,
) -> pd.DataFrame:
    out = df.copy()
    out[lat_col] = pd.to_numeric(out[lat_col], errors="coerce")
    out[lon_col] = pd.to_numeric(out[lon_col], errors="coerce")
    out = out.dropna(subset=[lat_col, lon_col]).copy()

    if origin_lng is None:
        origin_lng = math.floor(out[lon_col].min())
    if origin_lat is None:
        origin_lat = math.floor(out[lat_col].min())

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


def make_full_grid(bbox: Tuple[float, float, float, float], res: float) -> pd.DataFrame:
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


def summarize_occurrences(df: pd.DataFrame) -> Dict[str, Any]:
    summary: Dict[str, Any] = {
        "n_occurrence_rows": int(len(df)),
        "columns": list(df.columns),
    }
    for col in [
        "early_interval", "late_interval", "interval", "max_ma", "min_ma",
        "accepted_name", "genus", "family", "order", "formation", "lithology1", "environment"
    ]:
        if col in df.columns:
            summary[f"top_{col}"] = df[col].value_counts(dropna=True).head(10).to_dict()
    return summary


def macrostrat_point_query(lat: float, lng: float, scale: str = "medium", timeout: int = 30) -> Dict[str, Any]:
    params = {"lat": lat, "lng": lng, "scale": scale, "format": "json"}
    r = requests.get(MACROSTRAT_MAP_URL, params=params, timeout=timeout)
    r.raise_for_status()
    return r.json()


def extract_macrostrat_records(raw: Dict[str, Any]) -> List[Dict[str, Any]]:
    if not isinstance(raw, dict):
        return []
    if isinstance(raw.get("success"), dict):
        success = raw["success"]
        data = success.get("data")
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


def age_interval_overlaps(t_age: Any, b_age: Any, interval: Tuple[float, float]) -> Optional[bool]:
    """Return whether unit age interval overlaps target age interval.

    Ages are in Ma. Macrostrat usually gives t_age=younger/top age,
    b_age=older/bottom age. interval = (young_age, old_age).
    """
    try:
        top = float(t_age)
        bottom = float(b_age)
    except (TypeError, ValueError):
        return None

    target_young, target_old = interval
    return bool(bottom >= target_young and top <= target_old)


def make_geology_flags(props: Dict[str, Any]) -> Dict[str, Any]:
    lith_text = " ".join(str(props.get(k, "") or "") for k in ["lith", "descrip", "comments", "name", "strat_name"]).lower()
    interval_text = " ".join(str(props.get(k, "") or "") for k in ["best_int_name", "t_int_name", "b_int_name"]).lower()

    out: Dict[str, Any] = {}
    out["has_age_data"] = pd.notna(props.get("t_age")) and pd.notna(props.get("b_age"))
    out["age_overlaps_mesozoic"] = age_interval_overlaps(props.get("t_age"), props.get("b_age"), MESOZOIC)
    out["age_overlaps_cretaceous"] = age_interval_overlaps(props.get("t_age"), props.get("b_age"), CRETACEOUS)
    out["age_overlaps_jurassic"] = age_interval_overlaps(props.get("t_age"), props.get("b_age"), JURASSIC)
    out["age_overlaps_triassic"] = age_interval_overlaps(props.get("t_age"), props.get("b_age"), TRIASSIC)
    out["text_mentions_mesozoic"] = any(term in interval_text for term in ["mesozoic", "cretaceous", "jurassic", "triassic"])
    out["text_mentions_cretaceous"] = "cretaceous" in interval_text
    out["text_mentions_jurassic"] = "jurassic" in interval_text
    out["text_mentions_triassic"] = "triassic" in interval_text
    out["text_mentions_sedimentary"] = any(term in lith_text for term in SEDIMENTARY_TERMS)
    out["text_contains_sandstone"] = "sandstone" in lith_text
    out["text_contains_shale"] = "shale" in lith_text
    out["text_contains_mudstone"] = "mudstone" in lith_text
    out["text_contains_limestone"] = "limestone" in lith_text
    return out


def flatten_macrostrat_records(
    raw: Dict[str, Any],
    grid_id: str,
    lat: float,
    lng: float,
    label: int,
    occurrence_count: int,
) -> List[Dict[str, Any]]:
    records = extract_macrostrat_records(raw)
    rows: List[Dict[str, Any]] = []
    if not records:
        return [{
            "grid_id": grid_id,
            "lat": lat,
            "lng": lng,
            "label": int(label),
            "dinosaur_occurrence_count": int(occurrence_count),
            "status": "no_records",
            "record_index": None,
        }]

    fields = [
        "map_id", "source_id", "name", "strat_name", "lith", "descrip", "comments",
        "macro_units", "strat_names", "liths", "t_int_id", "t_int_age", "t_int_name",
        "b_int_id", "b_int_age", "b_int_name", "color", "t_age", "b_age", "best_int_name"
    ]

    for idx, rec in enumerate(records):
        props = rec.get("properties", rec) if isinstance(rec, dict) else {}
        row = {
            "grid_id": grid_id,
            "lat": lat,
            "lng": lng,
            "label": int(label),
            "dinosaur_occurrence_count": int(occurrence_count),
            "status": "ok",
            "record_index": idx,
        }
        for f in fields:
            row[f] = props.get(f) if isinstance(props, dict) else None
        row.update(make_geology_flags(props if isinstance(props, dict) else {}))
        rows.append(row)
    return rows


def sample_cells(dataset: pd.DataFrame, n_pos: int, n_bg: int, random_state: int = 42) -> pd.DataFrame:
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


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-name", default="Dinosauria", help="PBDB base_name, e.g. Dinosauria")
    parser.add_argument("--interval", default="Mesozoic")
    parser.add_argument("--lngmin", type=float, default=-125) #-130
    parser.add_argument("--lngmax", type=float, default=-102)  #-90
    parser.add_argument("--latmin", type=float, default=33) #25 
    parser.add_argument("--latmax", type=float, default=49) #60
    parser.add_argument("--res", type=float, default=0.1, help="Grid resolution in decimal degrees")
    parser.add_argument("--macrostrat-sample-positive", type=int, default=150)
    parser.add_argument("--macrostrat-sample-background", type=int, default=150)
    parser.add_argument("--macrostrat-scale", default="medium", choices=["tiny", "small", "medium", "large"])
    parser.add_argument("--sleep", type=float, default=0.2, help="Seconds to sleep between Macrostrat requests")
    parser.add_argument("--outdir", default="dinosaur_pilot_output_v3_West_USA")
    args = parser.parse_args()

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    bbox = (args.lngmin, args.lngmax, args.latmin, args.latmax)

    print("Fetching PBDB occurrences...")
    occ = fetch_pbdb_occurrences(args.base_name, args.interval, bbox)
    print(f"PBDB rows: {len(occ):,}")
    occ.to_csv(outdir / "pbdb_dinosaur_occurrences_raw.csv", index=False)

    lat_col, lon_col = find_lat_lon_columns(occ)
    occ_grid = add_grid_ids(occ, lat_col, lon_col, args.res, origin_lng=args.lngmin, origin_lat=args.latmin)

    # Optional diagnostic: occurrences that fall outside the generated grid.
    # They are kept in the raw file but excluded from label construction.
    max_i = int(round((args.lngmax - args.lngmin) / args.res))
    max_j = int(round((args.latmax - args.latmin) / args.res))
    inside = (
        (occ_grid["grid_i"] >= 0) & (occ_grid["grid_i"] < max_i) &
        (occ_grid["grid_j"] >= 0) & (occ_grid["grid_j"] < max_j)
    )
    occ_grid["inside_grid"] = inside
    occ_grid_inside = occ_grid[inside].copy()
    occ_grid.to_csv(outdir / "pbdb_dinosaur_occurrences_with_grid.csv", index=False)

    cell_counts = (
        occ_grid_inside.groupby(["grid_id"])
        .size()
        .reset_index(name="dinosaur_occurrence_count")
    )

    full_grid = make_full_grid(bbox, args.res)
    dataset = full_grid.merge(cell_counts, on="grid_id", how="left")
    dataset["dinosaur_occurrence_count"] = dataset["dinosaur_occurrence_count"].fillna(0).astype(int)
    dataset["label"] = (dataset["dinosaur_occurrence_count"] > 0).astype(int)
    dataset.to_csv(outdir / "grid_label_precheck.csv", index=False)

    summary = summarize_occurrences(occ)
    summary.update({
        "bbox": {"lngmin": args.lngmin, "lngmax": args.lngmax, "latmin": args.latmin, "latmax": args.latmax},
        "grid_resolution_degrees": args.res,
        "n_full_grid_cells": int(len(full_grid)),
        "n_occurrences_with_grid": int(len(occ_grid)),
        "n_occurrences_inside_grid": int(inside.sum()),
        "n_occurrences_outside_grid": int((~inside).sum()),
        "n_positive_grid_cells": int(dataset["label"].sum()),
        "positive_cell_rate": float(dataset["label"].mean()),
        "n_background_cells_loose": int((dataset["label"] == 0).sum()),
        "lat_column": lat_col,
        "lon_column": lon_col,
    })

    print("Querying Macrostrat geology attributes...")
    query_cells = sample_cells(dataset, args.macrostrat_sample_positive, args.macrostrat_sample_background)
    macro_rows: List[Dict[str, Any]] = []
    raw_examples: Dict[str, Any] = {}

    for _, row in query_cells.iterrows():
        lat = float(row["grid_lat_center"])
        lng = float(row["grid_lng_center"])
        grid_id = str(row["grid_id"])
        try:
            raw = macrostrat_point_query(lat, lng, scale=args.macrostrat_scale)
            if len(raw_examples) < 5:
                raw_examples[grid_id] = raw
            rows = flatten_macrostrat_records(
                raw=raw,
                grid_id=grid_id,
                lat=lat,
                lng=lng,
                label=int(row["label"]),
                occurrence_count=int(row["dinosaur_occurrence_count"]),
            )
        except Exception as e:
            rows = [{
                "grid_id": grid_id,
                "lat": lat,
                "lng": lng,
                "label": int(row["label"]),
                "dinosaur_occurrence_count": int(row["dinosaur_occurrence_count"]),
                "status": "error",
                "error": str(e),
                "record_index": None,
            }]
        macro_rows.extend(rows)
        if args.sleep > 0:
            time.sleep(args.sleep)

    macro = pd.DataFrame(macro_rows)
    macro.to_csv(outdir / "macrostrat_geology_attribute_check.csv", index=False)
    with open(outdir / "macrostrat_raw_examples.json", "w", encoding="utf-8") as f:
        json.dump(raw_examples, f, indent=2, default=str)

    if not macro.empty and "grid_id" in macro.columns:
        first_units = (
            macro.sort_values(["grid_id", "record_index"], na_position="last")
            .drop_duplicates("grid_id", keep="first")
            .copy()
        )
    else:
        first_units = pd.DataFrame()
    if not first_units.empty:
        first_units.to_csv(outdir / "macrostrat_first_unit_by_cell.csv", index=False)

    macro_summary: Dict[str, Any] = {
        "n_cells_queried": int(query_cells["grid_id"].nunique()) if not query_cells.empty else 0,
        "n_positive_cells_queried": int((query_cells["label"] == 1).sum()) if "label" in query_cells else 0,
        "n_background_cells_queried": int((query_cells["label"] == 0).sum()) if "label" in query_cells else 0,
        "n_macrostrat_rows": int(len(macro)),
        "status_counts": macro["status"].value_counts(dropna=False).to_dict() if "status" in macro.columns else {},
        "columns": list(macro.columns),
    }

    for col in [
        "lith", "best_int_name", "t_int_name", "b_int_name", "strat_name", "name",
        "age_overlaps_mesozoic", "age_overlaps_cretaceous", "age_overlaps_jurassic", "age_overlaps_triassic",
        "text_mentions_sedimentary"
    ]:
        if col in first_units.columns:
            macro_summary[f"first_unit_{col}_counts"] = first_units[col].value_counts(dropna=False).head(20).to_dict()

    if "label" in first_units.columns:
        by_label: Dict[str, Any] = {}
        for label_value, g in first_units.groupby("label"):
            label_key = "positive" if int(label_value) == 1 else "background"
            by_label[label_key] = {"n_cells": int(len(g))}
            for flag in ["age_overlaps_mesozoic", "age_overlaps_cretaceous", "age_overlaps_jurassic", "age_overlaps_triassic", "text_mentions_sedimentary"]:
                if flag in g.columns:
                    s = pd.Series(g[flag]).dropna()
                    by_label[label_key][f"{flag}_mean"] = float(s.astype(float).mean()) if s.size else None
        macro_summary["first_unit_flag_rates_by_label"] = by_label

    summary["macrostrat_attribute_check"] = macro_summary

    with open(outdir / "pilot_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, default=str)

    print("\nSummary:")
    compact = {k: v for k, v in summary.items() if k not in ["columns"]}
    print(json.dumps(compact, indent=2, default=str)[:6000])
    print(f"\nWrote output files to: {outdir.resolve()}")
    print("Key files:")
    print("  - grid_label_precheck.csv")
    print("  - macrostrat_geology_attribute_check.csv")
    print("  - macrostrat_first_unit_by_cell.csv")
    print("  - pilot_summary.json")


if __name__ == "__main__":
    main()
