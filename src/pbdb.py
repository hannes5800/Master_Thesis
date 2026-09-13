from __future__ import annotations
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
import pandas as pd
import requests

PBDB_OCCS_LIST_URL = "https://paleobiodb.org/data1.2/occs/list.json"
PBDB_OCCS_LIST_DOC_URL = "https://paleobiodb.org/data1.2/occs/list_doc.html"

def now_utc_iso() -> str:
    """Return the current UTC time as an ISO 8601 timestamp."""

    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()

def fetch_pbdb_occurrences(
    params: dict[str, Any],
    timeout: int = 30
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Query the PBDB occurrence-list endpoint and return raw occurrence records.
    Thesis-specific filtering and auditing should happen later in the dataset
    construction notebook.
    """

    query_started_at_utc = now_utc_iso()
    response = requests.get(PBDB_OCCS_LIST_URL, params=params, timeout=timeout)
    response.raise_for_status()
    query_finished_at_utc = now_utc_iso()

    response_json = response.json()
    records = response_json.get("records", [])

    if not isinstance(records, list):
        raise ValueError("PBDB response does not contain a list under the key 'records'.")

    metadata = {
        "source": "PBDB",
        "endpoint": PBDB_OCCS_LIST_URL,
        "documentation_url": PBDB_OCCS_LIST_DOC_URL,
        "request_url": response.url,
        "parameters": params,
        "query_started_at_utc": query_started_at_utc,
        "query_finished_at_utc": query_finished_at_utc,
        "json_file_written_at_utc": None,
        "parquet_file_written_at_utc": None,
        "n_records": len(records),
        "snapshot_role": "raw_target_occurrence_snapshot",
        "notes": (
            "Raw PBDB occurrence records saved before thesis-specific "
            "taxonomic filtering, occurrence auditing, grid assignment, or feature engineering."
        )
    }

    return records, metadata

def build_snapshot(records: list[dict[str, Any]], metadata: dict[str, Any]) -> dict[str, Any]:
    """Build the raw snapshot object for JSON storage."""

    return {
        "metadata": metadata,
        "records": records
    }

def write_json_snapshot(path: Path, snapshot: dict[str, Any]) -> dict[str, Any]:
    """Write the raw PBDB snapshot as JSON.
    The JSON snapshot is the main raw data file.
    """

    path.parent.mkdir(parents=True, exist_ok=True)

    snapshot["metadata"]["json_file_written_at_utc"] = now_utc_iso()

    with path.open("w", encoding="utf-8") as file:
        json.dump(snapshot, file, indent=2, ensure_ascii=False)

    return snapshot

def write_records_parquet(path: Path, records: list[dict[str, Any]]) -> str:
    """Write raw PBDB records as a convenience Parquet table."""

    path.parent.mkdir(parents=True, exist_ok=True)

    df = pd.DataFrame.from_records(records)
    parquet_file_written_at_utc = now_utc_iso()

    try:
        df.to_parquet(path, index=False)
    except ImportError as exc:
        raise RuntimeError(
            "Writing Parquet requires 'pyarrow' or 'fastparquet'. "
            "Install one of them or rerun the script with --no-parquet."
        ) from exc

    return parquet_file_written_at_utc

def print_download_summary(
    snapshot: dict[str, Any],
    json_path: Path,
    parquet_path: Path | None
) -> None:
    """Print a short console summary after the files are written."""

    metadata = snapshot["metadata"]

    print()
    print("PBDB target occurrence snapshot")
    print("--------------------------------")
    print(f"Records:        {metadata['n_records']:,}")
    print(f"Query started:  {metadata['query_started_at_utc']}")
    print(f"Query finished: {metadata['query_finished_at_utc']}")
    print(f"JSON file:      {json_path}")

    if parquet_path is not None:
        print(f"Parquet file:   {parquet_path}")