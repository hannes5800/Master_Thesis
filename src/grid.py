from __future__ import annotations
import json
import math
from pathlib import Path
from typing import Any
import pandas as pd

DEFAULT_BBOX = (-125.0, -102.0, 33.0, 49.0)
DEFAULT_RESOLUTION = 0.1
# Defining CRS = Coordinate Reference System
# Standard coordinate system used by GPS and most web APIs -> here just for metadata documentation
DEFAULT_CRS = "EPSG:4326" 

def validate_bbox(
    lng_min: float,
    lng_max: float,
    lat_min: float,
    lat_max: float,
) -> None:
    """Validate a longitude-latitude bounding box."""
    if lng_min >= lng_max:
        raise ValueError("lng_min must be smaller than lng_max.")

    if lat_min >= lat_max:
        raise ValueError("lat_min must be smaller than lat_max.")

def compute_grid_shape(
    lng_min: float,
    lng_max: float,
    lat_min: float,
    lat_max: float,
    resolution: float,
) -> tuple[int, int]:
    """Compute the number of grid columns and rows."""
    if resolution <= 0:
        raise ValueError("resolution must be greater than zero.")

    validate_bbox(
        lng_min=lng_min,
        lng_max=lng_max,
        lat_min=lat_min,
        lat_max=lat_max,
    )

    n_cols_exact = (lng_max - lng_min) / resolution
    n_rows_exact = (lat_max - lat_min) / resolution

    n_cols = int(round(n_cols_exact))
    n_rows = int(round(n_rows_exact))

    if not math.isclose(n_cols_exact, n_cols, rel_tol=0.0, abs_tol=1e-9):
        raise ValueError(
            "Longitude span is not evenly divisible by the grid resolution."
        )

    if not math.isclose(n_rows_exact, n_rows, rel_tol=0.0, abs_tol=1e-9):
        raise ValueError(
            "Latitude span is not evenly divisible by the grid resolution."
        )

    return n_cols, n_rows

def build_degree_grid(
    bbox: tuple[float, float, float, float] = DEFAULT_BBOX,
    resolution: float = DEFAULT_RESOLUTION,
    rounding_digits: int = 10,
) -> pd.DataFrame:
    """Build a regular longitude-latitude grid in decimal degrees.

    The bbox order is:
    (lng_min, lng_max, lat_min, lat_max)
    """
    lng_min, lng_max, lat_min, lat_max = bbox

    n_cols, n_rows = compute_grid_shape(
        lng_min=lng_min,
        lng_max=lng_max,
        lat_min=lat_min,
        lat_max=lat_max,
        resolution=resolution,
    )

    records = []
    cell_id = 1

    for row in range(n_rows):
        cell_lat_min = lat_min + row * resolution
        cell_lat_max = cell_lat_min + resolution
        centroid_lat = cell_lat_min + resolution / 2

        for col in range(n_cols):
            cell_lng_min = lng_min + col * resolution
            cell_lng_max = cell_lng_min + resolution
            centroid_lng = cell_lng_min + resolution / 2

            records.append(
                {
                    "cell_id": cell_id,
                    "row": row,
                    "col": col,
                    "lng_min": round(cell_lng_min, rounding_digits),
                    "lng_max": round(cell_lng_max, rounding_digits),
                    "lat_min": round(cell_lat_min, rounding_digits),
                    "lat_max": round(cell_lat_max, rounding_digits),
                    "centroid_lng": round(centroid_lng, rounding_digits),
                    "centroid_lat": round(centroid_lat, rounding_digits),
                }
            )

            cell_id += 1

    return pd.DataFrame.from_records(records)

def write_grid_parquet(path: Path, grid: pd.DataFrame) -> None:
    """Write the grid as a Parquet table."""
    path.parent.mkdir(parents=True, exist_ok=True)

    try:
        grid.to_parquet(path, index=False)
    except ImportError as exc:
        raise RuntimeError(
            "Writing Parquet requires 'pyarrow' or 'fastparquet'. "
            "Install one of them before building the grid."
        ) from exc

def write_metadata_json(path: Path, metadata: dict[str, Any]) -> None:
    """Write grid metadata as JSON."""
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as file:
        json.dump(metadata, file, indent=2, ensure_ascii=False)

def point_to_grid_cell(
    lng: float,
    lat: float,
    bbox: tuple[float, float, float, float] = DEFAULT_BBOX,
    resolution: float = DEFAULT_RESOLUTION,
    epsilon: float = 1e-12,
) -> tuple[int | None, int | None, int | None]:
    """Assign one longitude-latitude point to a grid cell.

    Returns:
    (cell_id, row, col)

    The study-area outer boundary is included. Internal grid boundaries are
    assigned to the cell to the east or north. Points exactly on the maximum
    longitude or latitude boundary are assigned to the final column or row.
    """
    lng_min, lng_max, lat_min, lat_max = bbox

    n_cols, n_rows = compute_grid_shape(
        lng_min=lng_min,
        lng_max=lng_max,
        lat_min=lat_min,
        lat_max=lat_max,
        resolution=resolution,
    )

    if pd.isna(lng) or pd.isna(lat):
        return None, None, None

    lng = float(lng)
    lat = float(lat)

    if lng < lng_min - epsilon or lng > lng_max + epsilon:
        return None, None, None

    if lat < lat_min - epsilon or lat > lat_max + epsilon:
        return None, None, None

    lng = min(max(lng, lng_min), lng_max)
    lat = min(max(lat, lat_min), lat_max)

    col = int(math.floor(((lng - lng_min) / resolution) + epsilon))
    row = int(math.floor(((lat - lat_min) / resolution) + epsilon))

    col = min(max(col, 0), n_cols - 1)
    row = min(max(row, 0), n_rows - 1)

    cell_id = row * n_cols + col + 1

    return cell_id, row, col

def assign_points_to_grid(
    points: pd.DataFrame,
    lng_col: str = "lng",
    lat_col: str = "lat",
    bbox: tuple[float, float, float, float] = DEFAULT_BBOX,
    resolution: float = DEFAULT_RESOLUTION,
) -> pd.DataFrame:
    """Assign longitude-latitude points to thesis grid cells.

    The returned table contains the original columns plus:
    - cell_id
    - grid_row
    - grid_col
    - inside_grid
    """
    missing_columns = [col for col in [lng_col, lat_col] if col not in points.columns]

    if missing_columns:
        raise ValueError(f"Point table is missing required columns: {missing_columns}")

    result = points.copy()

    lng_values = pd.to_numeric(result[lng_col], errors="coerce")
    lat_values = pd.to_numeric(result[lat_col], errors="coerce")

    cell_ids = []
    rows = []
    cols = []
    inside_grid = []

    for lng, lat in zip(lng_values, lat_values):
        cell_id, row, col = point_to_grid_cell(
            lng=lng,
            lat=lat,
            bbox=bbox,
            resolution=resolution,
        )

        cell_ids.append(cell_id)
        rows.append(row)
        cols.append(col)
        inside_grid.append(cell_id is not None)

    result["cell_id"] = pd.Series(cell_ids, index=result.index, dtype="Int64")
    result["grid_row"] = pd.Series(rows, index=result.index, dtype="Int64")
    result["grid_col"] = pd.Series(cols, index=result.index, dtype="Int64")
    result["inside_grid"] = inside_grid

    return result
