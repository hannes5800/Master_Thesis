from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path
import requests

# Allowing imports from src/ when the script is run from the repository root
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.macrostrat import (  # noqa: E402
    MACROSTRAT_LITHOLOGY_DEFINITIONS_URL,
    now_utc_iso,
    fetch_macrostrat_lithology_definitions
)

DEFAULT_OUTPUT_PATH = PROJECT_ROOT / "data" / "raw" / "macrostrat_lithology_definitions_raw.json"
DEFAULT_METADATA_PATH = PROJECT_ROOT / "data" / "raw" / "macrostrat_lithology_definitions_metadata.json"

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Query and save the Macrostrat lithology definitions.")

    parser.add_argument(
        "--out-json",
        type=Path,
        default=DEFAULT_OUTPUT_PATH,
        help="Output path for the raw lithology-definitions JSON."
    )

    parser.add_argument(
        "--out-metadata",
        type=Path,
        default=DEFAULT_METADATA_PATH,
        help="Output path for the query metadata JSON."
    )

    parser.add_argument(
        "--timeout",
        type=int,
        default=60,
        help="Request timeout in seconds."
    )

    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Allow existing output files to be replaced."
    )

    return parser.parse_args()

def path_for_metadata(path: Path) -> str:
    """Return a project-relative path when possible."""

    try:
        return path.resolve().relative_to(PROJECT_ROOT).as_posix()
    except ValueError:
        return str(path.resolve())

def main() -> None:
    args = parse_args()

    existing_paths = [
        path
        for path in [args.out_json, args.out_metadata]
        if path.exists()
    ]

    if existing_paths and not args.overwrite:
        raise FileExistsError(
            "Macrostrat lithology-definition output already exists. "
            "Use --overwrite only if replacement is intentional."
        )

    with requests.Session() as session:
        response_json = fetch_macrostrat_lithology_definitions(session=session, timeout=args.timeout)

    retrieved_at_utc = now_utc_iso()
    definition_records = response_json.get("success", {}).get("data")

    n_definition_records = len(definition_records)

    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_metadata.parent.mkdir(parents=True, exist_ok=True)

    with args.out_json.open("w", encoding="utf-8") as file:
        json.dump(response_json, file, indent=2, ensure_ascii=False)

    metadata = {
        "source": "Macrostrat",
        "endpoint": MACROSTRAT_LITHOLOGY_DEFINITIONS_URL,
        "retrieved_at_utc": retrieved_at_utc,
        "output_json_path": path_for_metadata(args.out_json),
        "n_definition_records": n_definition_records,
        "script": "scripts/query_macrostrat_lithology_definitions.py",
        "snapshot_role": "raw_macrostrat_lithology_definitions_snapshot"
    }

    with args.out_metadata.open("w", encoding="utf-8") as file:
        json.dump( metadata, file, indent=2, ensure_ascii=False)

    print("Macrostrat lithology definitions saved.")
    print(f"Definitions:    {n_definition_records:,}")
    print(f"Raw JSON:       {args.out_json}")
    print(f"Metadata JSON:  {args.out_metadata}")

if __name__ == "__main__":
    main()