from __future__ import annotations
import json
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
import pandas as pd
import requests

MACROSTRAT_MAP_UNITS_URL = "https://macrostrat.org/api/v2/geologic_units/map"
MACROSTRAT_API_DOC_URL = "https://macrostrat.org/api"
MACROSTRAT_LITHOLOGY_DEFINITIONS_URL = "https://macrostrat.org/api/v2/defs/lithologies?all"

REQUIRED_GRID_COLUMNS = [
    "cell_id",
    "row",
    "col",
    "centroid_lng",
    "centroid_lat",
]

def now_utc_iso() -> str:
    """Return the current UTC time as an ISO 8601 timestamp."""
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()

def read_grid_cells(path: Path) -> pd.DataFrame:
    """Read the saved thesis grid from a Parquet file."""
    if not path.exists():
        raise FileNotFoundError(f"Grid file not found: {path}")

    if path.suffix.lower() != ".parquet":
        raise ValueError("The Macrostrat query script expects a .parquet grid file.")

    return pd.read_parquet(path)

def validate_grid_cells(grid: pd.DataFrame) -> pd.DataFrame:
    """Validate the grid columns needed for Macrostrat centroid queries."""
    missing_columns = [col for col in REQUIRED_GRID_COLUMNS if col not in grid.columns]

    if missing_columns:
        raise ValueError(f"Grid file is missing required columns: {missing_columns}")

    grid = grid.copy()

    if grid["cell_id"].isna().any():
        raise ValueError("Column 'cell_id' contains missing values.")

    if grid["cell_id"].duplicated().any():
        n_duplicates = int(grid["cell_id"].duplicated().sum())
        raise ValueError(f"Column 'cell_id' contains {n_duplicates} duplicate values.")

    for col in ["row", "col", "centroid_lng", "centroid_lat"]:
        grid[col] = pd.to_numeric(grid[col], errors="coerce")

        if grid[col].isna().any():
            n_missing = int(grid[col].isna().sum())
            raise ValueError(f"Column '{col}' contains {n_missing} missing or invalid values.")

    return grid

def build_query_params(
    lng: float,
    lat: float,
    scale: str,
) -> dict[str, Any]:
    """Build query parameters for one Macrostrat map-unit point query."""
    return {
        "lat": float(lat),
        "lng": float(lng),
        "scale": scale,
        "format": "json",
    }

def extract_macrostrat_units(response_json: dict[str, Any]) -> list[dict[str, Any]]:
    """Extract geologic-unit records from known Macrostrat response shapes."""
    if not isinstance(response_json, dict):
        return []

    success = response_json.get("success")
    if isinstance(success, dict):
        data = success.get("data")

        if isinstance(data, list):
            return [record for record in data if isinstance(record, dict)]

        if isinstance(data, dict):
            return [data]

    data = response_json.get("data")
    if isinstance(data, list):
        return [record for record in data if isinstance(record, dict)]

    if isinstance(data, dict):
        return [data]

    features = response_json.get("features")
    if isinstance(features, list):
        records = []

        for feature in features:
            if not isinstance(feature, dict):
                continue

            properties = feature.get("properties")
            if isinstance(properties, dict):
                records.append(properties)
            else:
                records.append(feature)

        return records

    return []

def fetch_macrostrat_cell(
    session: requests.Session,
    cell_id: int,
    row: int,
    col: int,
    centroid_lng: float,
    centroid_lat: float,
    scale: str = "medium",
    timeout: int = 60,
    max_retries: int = 3,
    retry_sleep_seconds: float = 2.0,
) -> dict[str, Any]:
    """Query Macrostrat for one grid-cell centroid."""
    params = build_query_params(
        lng=centroid_lng,
        lat=centroid_lat,
        scale=scale,
    )

    query_started_at_utc = now_utc_iso()

    last_error = None
    last_http_status = None
    last_request_url = None
    last_response_json = None

    for attempt in range(1, max_retries + 2):
        try:
            response = session.get(
                MACROSTRAT_MAP_UNITS_URL,
                params=params,
                timeout=timeout,
            )

            last_http_status = response.status_code
            last_request_url = response.url

            try:
                response_json = response.json()
            except ValueError:
                response_json = None

            last_response_json = response_json

            if not response.ok:
                last_error = f"HTTP {response.status_code}"
            elif not isinstance(response_json, dict):
                last_error = "Response is not a JSON object."
            else:
                units = extract_macrostrat_units(response_json)
                query_finished_at_utc = now_utc_iso()
                status = "ok" if len(units) > 0 else "no_records"

                return {
                    "cell_id": int(cell_id),
                    "row": int(row),
                    "col": int(col),
                    "centroid_lng": float(centroid_lng),
                    "centroid_lat": float(centroid_lat),
                    "status": status,
                    "http_status": last_http_status,
                    "n_units": len(units),
                    "attempts": attempt,
                    "query_started_at_utc": query_started_at_utc,
                    "query_finished_at_utc": query_finished_at_utc,
                    "request": {
                        "endpoint": MACROSTRAT_MAP_UNITS_URL,
                        "url": last_request_url,
                        "parameters": params,
                    },
                    "error": None,
                    "response_json": response_json,
                }

        except requests.RequestException as exc:
            last_error = str(exc)

        if attempt <= max_retries:
            time.sleep(retry_sleep_seconds)

    query_finished_at_utc = now_utc_iso()

    return {
        "cell_id": int(cell_id),
        "row": int(row),
        "col": int(col),
        "centroid_lng": float(centroid_lng),
        "centroid_lat": float(centroid_lat),
        "status": "error",
        "http_status": last_http_status,
        "n_units": None,
        "attempts": max_retries + 1,
        "query_started_at_utc": query_started_at_utc,
        "query_finished_at_utc": query_finished_at_utc,
        "request": {
            "endpoint": MACROSTRAT_MAP_UNITS_URL,
            "url": last_request_url,
            "parameters": params,
        },
        "error": last_error,
        "response_json": last_response_json,
    }

def append_jsonl_record(path: Path, record: dict[str, Any]) -> None:
    """Append one record to a JSONL file."""
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("a", encoding="utf-8") as file:
        file.write(json.dumps(record, ensure_ascii=False))
        file.write("\n")

def read_latest_cell_statuses(path: Path) -> dict[str, str]:
    """Read the latest recorded status for each cell ID in an existing JSONL file."""
    if not path.exists():
        return {}

    statuses = {}

    with path.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()

            if not line:
                continue

            try:
                record = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(
                    f"Invalid JSON on line {line_number} of existing JSONL file: {path}"
                ) from exc

            cell_id = record.get("cell_id")
            status = record.get("status")

            if cell_id is not None and status is not None:
                statuses[str(cell_id)] = str(status)

    return statuses

def count_statuses(statuses: dict[str, str]) -> dict[str, int]:
    """Count status values in a cell-status dictionary."""
    counts = {}

    for status in statuses.values():
        counts[status] = counts.get(status, 0) + 1

    return counts

def write_metadata_json(path: Path, metadata: dict[str, Any]) -> None:
    """Write Macrostrat query metadata as JSON."""
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as file:
        json.dump(metadata, file, indent=2, ensure_ascii=False)

def fetch_macrostrat_lithology_definitions(session: requests.Session, timeout: int = 30) -> dict[str, Any]:
    """Query the Macrostrat lithology-definitions endpoint."""
    response = session.get(MACROSTRAT_LITHOLOGY_DEFINITIONS_URL, timeout=timeout)
    response.raise_for_status()
    response_json = response.json()

    if not isinstance(response_json, dict):
        raise ValueError("Macrostrat lithology definitions response is not a JSON object.")

    definition_records = response_json.get("success", {}).get("data")

    if not isinstance(definition_records, list):
        raise ValueError("Macrostrat lithology definitions response does not contain 'success.data' as a list.")

    return response_json