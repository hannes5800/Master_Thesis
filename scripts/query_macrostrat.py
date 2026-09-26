from __future__ import annotations
import argparse
import sys
import time
from pathlib import Path
import requests

# Allowing imports from src/ when the script is run from the repository root
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.macrostrat import (  # noqa: E402
    MACROSTRAT_API_DOC_URL,
    MACROSTRAT_MAP_UNITS_URL,
    append_jsonl_record,
    count_statuses,
    fetch_macrostrat_cell,
    now_utc_iso,
    read_grid_cells,
    read_latest_cell_statuses,
    validate_grid_cells,
    write_metadata_json
)

DEFAULT_GRID_PATH = PROJECT_ROOT / "data" / "interim" / "grid_cells.parquet"
DEFAULT_JSONL_PATH = PROJECT_ROOT / "data" / "raw" / "macrostrat_grid_cell_responses_raw.jsonl"
DEFAULT_METADATA_PATH = PROJECT_ROOT / "data" / "raw" / "macrostrat_grid_cell_responses_metadata.json"

COMPLETED_STATUSES = {"ok", "no_records"}

def path_for_metadata(path: Path) -> str:
    """Return a project-relative path when possible."""

    try:
        return str(path.resolve().relative_to(PROJECT_ROOT))
    except ValueError:
        return str(path)

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Query raw Macrostrat geologic-unit responses for grid-cell centroids.")

    parser.add_argument(
        "--grid",
        type=Path,
        default=DEFAULT_GRID_PATH,
        help="Input grid Parquet file."
    )

    parser.add_argument(
        "--out-jsonl",
        type=Path,
        default=DEFAULT_JSONL_PATH,
        help="Output JSONL path for raw Macrostrat responses."
    )

    parser.add_argument(
        "--out-metadata",
        type=Path,
        default=DEFAULT_METADATA_PATH,
        help="Output JSON path for Macrostrat query metadata."
    )

    parser.add_argument(
        "--scale",
        default="medium",
        help="Macrostrat map scale parameter."
    )

    parser.add_argument(
        "--timeout",
        type=int,
        default=60,
        help="Request timeout in seconds."
    )

    parser.add_argument(
        "--max-retries",
        type=int,
        default=3,
        help="Number of retries after the first request attempt."
    )

    parser.add_argument(
        "--retry-sleep-seconds",
        type=float,
        default=2.0,
        help="Seconds to wait between retry attempts."
    )

    parser.add_argument(
        "--sleep-seconds",
        type=float,
        default=0.05,
        help="Seconds to wait between cell queries."
    )

    parser.add_argument(
        "--progress-every",
        type=int,
        default=250,
        help="Print progress after this many queried cells."
    )

    parser.add_argument(
        "--cell-ids",
        type=int,
        nargs="+",
        default=None,
        help="Optional list of specific cell IDs to query."
    )

    parser.add_argument(
        "--max-cells",
        type=int,
        default=None,
        help="Optional maximum number of cells to query in this run."
    )

    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Delete existing output files before querying."
    )

    return parser.parse_args()

def main() -> None:
    args = parse_args()

    if args.overwrite:
        args.out_jsonl.unlink(missing_ok=True)
        args.out_metadata.unlink(missing_ok=True)

    print("Reading grid cells...")
    grid = read_grid_cells(args.grid)
    grid = validate_grid_cells(grid)

    latest_statuses_before = read_latest_cell_statuses(args.out_jsonl)

    completed_cell_ids = {
        cell_id
        for cell_id, status in latest_statuses_before.items()
        if status in COMPLETED_STATUSES
    }

    cells_to_query = grid[
        ~grid["cell_id"].astype(str).isin(completed_cell_ids)
    ].copy()

    if args.cell_ids is not None:
        selected_cell_ids = set(args.cell_ids)
        cells_to_query = cells_to_query[
            cells_to_query["cell_id"].isin(selected_cell_ids)
        ].copy()

    if args.max_cells is not None:
        cells_to_query = cells_to_query.head(args.max_cells)

    n_input_cells = len(grid)
    n_completed_before = len(completed_cell_ids)
    n_to_query = len(cells_to_query)

    print()
    print("Macrostrat grid-cell query")
    print("--------------------------")
    print(f"Input grid cells:          {n_input_cells:,}")
    print(f"Completed before run:      {n_completed_before:,}")
    print(f"Cells to query this run:   {n_to_query:,}")
    print(f"Output JSONL:              {args.out_jsonl}")
    print()

    status_counts_this_run = {
        "ok": 0,
        "no_records": 0,
        "error": 0
    }

    run_started_at_utc = now_utc_iso()

    with requests.Session() as session:
        for query_number, (_, row) in enumerate(cells_to_query.iterrows(), start=1):
            record = fetch_macrostrat_cell(
                session=session,
                cell_id=int(row["cell_id"]),
                row=int(row["row"]),
                col=int(row["col"]),
                centroid_lng=float(row["centroid_lng"]),
                centroid_lat=float(row["centroid_lat"]),
                scale=args.scale,
                timeout=args.timeout,
                max_retries=args.max_retries,
                retry_sleep_seconds=args.retry_sleep_seconds
            )

            append_jsonl_record(args.out_jsonl, record)

            status = record["status"]
            status_counts_this_run[status] = status_counts_this_run.get(status, 0) + 1

            if args.progress_every > 0 and query_number % args.progress_every == 0:
                print(
                    f"Queried {query_number:,}/{n_to_query:,} cells "
                    f"(ok={status_counts_this_run.get('ok', 0):,}, "
                    f"no_records={status_counts_this_run.get('no_records', 0):,}, "
                    f"error={status_counts_this_run.get('error', 0):,})"
                )

            if args.sleep_seconds > 0:
                time.sleep(args.sleep_seconds)

    run_finished_at_utc = now_utc_iso()

    latest_statuses_after = read_latest_cell_statuses(args.out_jsonl)
    status_counts_after = count_statuses(latest_statuses_after)

    metadata = {
        "source": "Macrostrat",
        "endpoint": MACROSTRAT_MAP_UNITS_URL,
        "documentation_url": MACROSTRAT_API_DOC_URL,
        "input_grid_path": path_for_metadata(args.grid),
        "output_jsonl_path": path_for_metadata(args.out_jsonl),
        "query_started_at_utc": run_started_at_utc,
        "query_finished_at_utc": run_finished_at_utc,
        "n_input_grid_cells": n_input_cells,
        "n_completed_cells_before_run": n_completed_before,
        "n_cells_queried_this_run": n_to_query,
        "n_cells_with_latest_status_after_run": len(latest_statuses_after),
        "status_counts_this_run": status_counts_this_run,
        "latest_status_counts_after_run": status_counts_after,
        "completed_statuses": sorted(COMPLETED_STATUSES),
        "query_parameters_fixed": {
            "scale": args.scale,
            "format": "json"
        },
        "grid_columns_used": [
            "cell_id",
            "row",
            "col",
            "centroid_lng",
            "centroid_lat"
        ],
        "script": "scripts/query_macrostrat.py",
        "snapshot_role": "raw_macrostrat_grid_cell_response_snapshot",
        "notes": (
            "Raw Macrostrat responses saved for grid-cell centroid queries before "
            "geologic-unit parsing, age-overlap calculation, or feature engineering. "
            "The JSONL file is append-based. If a cell is retried after an earlier error, "
            "the latest record for that cell should be used during parsing."
        )
    }

    write_metadata_json(args.out_metadata, metadata)

    print()
    print("Macrostrat query finished")
    print("-------------------------")
    print(f"Queried this run:          {n_to_query:,}")
    print(f"Latest cell statuses:      {len(latest_statuses_after):,}")
    print(f"OK after run:              {status_counts_after.get('ok', 0):,}")
    print(f"No records after run:      {status_counts_after.get('no_records', 0):,}")
    print(f"Errors after run:          {status_counts_after.get('error', 0):,}")
    print(f"Metadata file:             {args.out_metadata}")

if __name__ == "__main__":
    main()