from __future__ import annotations
import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.grid import (  # noqa: E402
    DEFAULT_BBOX,
    DEFAULT_CRS,
    DEFAULT_RESOLUTION,
    build_degree_grid,
    compute_grid_shape,
    write_grid_parquet,
    write_metadata_json,
)

DEFAULT_GRID_PATH = PROJECT_ROOT / "data" / "interim" / "grid_cells.parquet"
DEFAULT_METADATA_PATH = PROJECT_ROOT / "data" / "interim" / "grid_cells_metadata.json"

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build the thesis longitude-latitude analysis grid."
    )

    parser.add_argument(
        "--lng-min",
        type=float,
        default=DEFAULT_BBOX[0],
        help="Minimum longitude of the study area.",
    )

    parser.add_argument(
        "--lng-max",
        type=float,
        default=DEFAULT_BBOX[1],
        help="Maximum longitude of the study area.",
    )

    parser.add_argument(
        "--lat-min",
        type=float,
        default=DEFAULT_BBOX[2],
        help="Minimum latitude of the study area.",
    )

    parser.add_argument(
        "--lat-max",
        type=float,
        default=DEFAULT_BBOX[3],
        help="Maximum latitude of the study area.",
    )

    parser.add_argument(
        "--resolution",
        type=float,
        default=DEFAULT_RESOLUTION,
        help="Grid resolution in decimal degrees.",
    )

    parser.add_argument(
        "--out-grid",
        type=Path,
        default=DEFAULT_GRID_PATH,
        help="Output path for the grid Parquet file.",
    )

    parser.add_argument(
        "--out-metadata",
        type=Path,
        default=DEFAULT_METADATA_PATH,
        help="Output path for the grid metadata JSON file.",
    )

    return parser.parse_args()

def main() -> None:
    args = parse_args()

    bbox = (
        args.lng_min,
        args.lng_max,
        args.lat_min,
        args.lat_max,
    )

    print("Building thesis analysis grid...")

    grid = build_degree_grid(
        bbox=bbox,
        resolution=args.resolution,
    )

    n_cols, n_rows = compute_grid_shape(
        lng_min=args.lng_min,
        lng_max=args.lng_max,
        lat_min=args.lat_min,
        lat_max=args.lat_max,
        resolution=args.resolution,
    )

    write_grid_parquet(args.out_grid, grid)

    metadata = {
        "source": "thesis_grid_construction",
        "grid_role": "analysis_grid_for_presence_background_modelling_and_macrostrat_queries",
        "grid_path": str(args.out_grid.relative_to(PROJECT_ROOT)),
        "script": "scripts/build_grid.py",
        "bbox": {
            "lng_min": args.lng_min,
            "lng_max": args.lng_max,
            "lat_min": args.lat_min,
            "lat_max": args.lat_max,
        },
        "resolution_degrees": args.resolution,
        "crs": DEFAULT_CRS,
        "coordinate_units": "decimal degrees",
        "n_cols": n_cols,
        "n_rows": n_rows,
        "n_cells": len(grid),
        "row_order": "south_to_north",
        "column_order": "west_to_east",
        "cell_id_format": "integer sequence starting at 1, ordered by row from south to north and column from west to east",
        "boundary_rule": {
            "study_area_boundary": (
                "The outer study-area boundary is included: "
                "lng_min <= longitude <= lng_max and "
                "lat_min <= latitude <= lat_max."
            ),
            "internal_grid_boundaries": (
                "Internal grid boundaries are assigned consistently to one cell. "
                "A point on an internal boundary is assigned to the cell to the east "
                "or north."
            ),
            "maximum_boundary": (
                "Points exactly on lng_max or lat_max are assigned to the final "
                "column or final row."
            ),
        },
        "columns": list(grid.columns),
        "notes": (
            "The grid is a regular longitude-latitude grid in EPSG:4326. "
            "Grid cells are measured in decimal degrees and are not equal-area "
            "cells in kilometres. Centroids are used as Macrostrat query points."
        ),
    }

    write_metadata_json(args.out_metadata, metadata)

    print()
    print("Grid construction finished")
    print("--------------------------")
    print(f"Grid cells:      {len(grid):,}")
    print(f"Rows:            {n_rows:,}")
    print(f"Columns:         {n_cols:,}")
    print(f"Grid file:       {args.out_grid}")
    print(f"Metadata file:   {args.out_metadata}")

if __name__ == "__main__":
    main()
