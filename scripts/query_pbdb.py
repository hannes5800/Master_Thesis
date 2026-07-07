from __future__ import annotations
import argparse
import sys
from pathlib import Path

# Allow imports from src/ when the script is run from the repository root
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.pbdb import (  # noqa: E402
    build_snapshot,
    fetch_pbdb_occurrences,
    print_download_summary,
    write_json_snapshot,
    write_records_parquet,
)

# Query parameters for PBDB Data Service: List of fossil occurrences
# Docs: https://paleobiodb.org/data1.2/occs/list_doc.html
PBDB_TARGET_PARAMS = {
    "base_name": "Dinosauria^Aves",
    "interval": "Mesozoic",
    "timerule": "major",
    "lngmin": -125.0,
    "lngmax": -102.0,
    "latmin": 33.0,
    "latmax": 49.0,
    "cc": "US",
    "show": "coords,classext,ident,loc,time,strat,lith,env,ref,coll",
    "vocab": "pbdb",
    "order": "id",
}

DEFAULT_JSON_PATH = PROJECT_ROOT / "data" / "raw" / "pbdb_target_occurrences_raw.json"
DEFAULT_PARQUET_PATH = PROJECT_ROOT /"data" / "raw" / "pbdb_target_occurrences_raw.parquet"

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Download the raw PBDB target occurrence snapshot for the thesis."
    )

    parser.add_argument(
        "--out-json",
        type=Path,
        default=DEFAULT_JSON_PATH,
        help="Output path for the raw PBDB JSON snapshot",
    )

    parser.add_argument(
        "--out-parquet",
        type=Path,
        default=DEFAULT_PARQUET_PATH,
        help="Output path for the raw PBDB Parquet convenience table",
    )

    parser.add_argument(
        "--no-parquet",
        action="store_true",
        help="Skip writing the Parquet convenience table",
    )

    parser.add_argument(
        "--timeout",
        type=int,
        default=120,
        help="PBDB request timeout in seconds",
    )

    return parser.parse_args()

def main() -> None:
    args = parse_args()

    print("Querying PBDB target occurrences...")

    records, metadata = fetch_pbdb_occurrences(
        params=PBDB_TARGET_PARAMS,
        timeout=args.timeout,
    )

    snapshot = build_snapshot(records=records, metadata=metadata)

    parquet_path = None
    if not args.no_parquet:
        parquet_written_at_utc = write_records_parquet(args.out_parquet, records)
        snapshot["metadata"]["parquet_file_written_at_utc"] = parquet_written_at_utc
        parquet_path = args.out_parquet

    written_snapshot = write_json_snapshot(args.out_json, snapshot)

    print_download_summary(
        snapshot=written_snapshot,
        json_path=args.out_json,
        parquet_path=parquet_path,
    )


if __name__ == "__main__":
    main()
