from __future__ import annotations
import hashlib
import json
import os
from pathlib import Path
from typing import Any
import numpy as np
import pandas as pd


def _normalize_for_json(value: Any) -> Any:
    """Convert supported values into a stable JSON-compatible form."""

    if isinstance(value, dict):
        return {
            str(key): _normalize_for_json(value[key])
            for key in sorted(value, key=str)
        }

    if isinstance(value, (list, tuple)):
        return [_normalize_for_json(item) for item in value]

    if isinstance(value, set):
        return sorted(_normalize_for_json(item) for item in value)

    if isinstance(value, Path):
        return str(value)

    if isinstance(value, np.generic):
        return value.item()

    if value is None or isinstance(value, (str, int, bool)):
        return value

    if isinstance(value, float):
        if not np.isfinite(value):
            raise ValueError("Checkpoint metadata contains a non-finite number.")

        return value

    raise TypeError(
        f"Unsupported checkpoint-metadata type: {type(value).__name__}"
    )


def make_signature(value: Any) -> str:
    """Create a reproducible SHA-256 signature from JSON-compatible content."""

    normalized_value = _normalize_for_json(value)

    serialized_value = json.dumps(
        normalized_value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False
    )

    return hashlib.sha256(serialized_value.encode("utf-8")).hexdigest()


def prepare_checkpoint_stage(
    checkpoint_directory: Path,
    settings: dict[str, Any]
) -> str:
    """Create or validate the metadata for one checkpoint stage."""

    checkpoint_directory.mkdir(parents=True, exist_ok=True)

    normalized_settings = _normalize_for_json(settings)
    expected_signature = make_signature(normalized_settings)

    metadata = {
        "signature": expected_signature,
        "settings": normalized_settings
    }

    metadata_path = checkpoint_directory / "checkpoint_metadata.json"

    if metadata_path.exists():
        existing_metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        existing_signature = existing_metadata.get("signature")

        if existing_signature != expected_signature:
            raise ValueError(
                "The checkpoint metadata does not match the current experiment. "
                "Use a new checkpoint directory or remove the old checkpoint "
                "before rerunning the changed setup."
            )
    else:
        temporary_path = metadata_path.with_name(metadata_path.name + ".tmp")

        temporary_path.write_text(
            json.dumps(metadata, indent=2, ensure_ascii=False),
            encoding="utf-8"
        )

        os.replace(temporary_path, metadata_path)

    return expected_signature


def load_fold_results(
    checkpoint_path: Path,
    columns: list[str],
    search_stage: str,
    model_key: str,
    valid_configuration_ids: set[str],
    valid_folds: set[int]
) -> pd.DataFrame:
    """Load and validate saved fold-level results."""

    if not checkpoint_path.exists():
        return pd.DataFrame(columns=columns)

    results = pd.read_parquet(checkpoint_path)

    missing_columns = sorted(set(columns) - set(results.columns))
    unexpected_columns = sorted(set(results.columns) - set(columns))

    if missing_columns or unexpected_columns:
        raise ValueError(
            f"Invalid checkpoint columns in {checkpoint_path.name}. "
            f"Missing: {missing_columns}. Unexpected: {unexpected_columns}."
        )

    results = results[columns].copy()

    if results.duplicated(["configuration_id", "fold"]).any():
        raise ValueError(
            f"Duplicate configuration-fold rows occur in {checkpoint_path.name}."
        )

    if not results["search_stage"].eq(search_stage).all():
        raise ValueError(
            f"Unexpected search-stage values occur in {checkpoint_path.name}."
        )

    if not results["model_key"].eq(model_key).all():
        raise ValueError(
            f"Unexpected model keys occur in {checkpoint_path.name}."
        )

    saved_configuration_ids = set(results["configuration_id"])

    if not saved_configuration_ids.issubset(valid_configuration_ids):
        raise ValueError(
            f"Unknown configuration identifiers occur in {checkpoint_path.name}."
        )

    saved_folds = set(results["fold"].astype(int))

    if not saved_folds.issubset(valid_folds):
        raise ValueError(
            f"Unknown spatial folds occur in {checkpoint_path.name}."
        )

    for column in [
        "average_precision",
        "roc_auc",
        "fit_seconds",
        "prediction_seconds"
    ]:
        if column in results and not np.isfinite(results[column]).all():
            raise ValueError(
                f"Non-finite values occur in {column} in "
                f"{checkpoint_path.name}."
            )

    if "average_precision" in results:
        if ((results["average_precision"] < 0) | (
            results["average_precision"] > 1
        )).any():
            raise ValueError(
                f"Invalid Average Precision values occur in "
                f"{checkpoint_path.name}."
            )

    if "roc_auc" in results:
        if ((results["roc_auc"] < 0) | (results["roc_auc"] > 1)).any():
            raise ValueError(
                f"Invalid ROC-AUC values occur in {checkpoint_path.name}."
            )

    return (
        results
        .sort_values(["configuration_id", "fold"])
        .reset_index(drop=True)
    )


def append_fold_result(
    results: pd.DataFrame,
    result_row: dict[str, Any],
    checkpoint_path: Path,
    columns: list[str]
) -> pd.DataFrame:
    """Append one completed fold and atomically update its checkpoint."""

    if set(result_row) != set(columns):
        missing_columns = sorted(set(columns) - set(result_row))
        unexpected_columns = sorted(set(result_row) - set(columns))

        raise ValueError(
            f"The new checkpoint row has invalid fields. "
            f"Missing: {missing_columns}. Unexpected: {unexpected_columns}."
        )

    new_result = pd.DataFrame([result_row], columns=columns)
    if results.empty:
        updated_results = new_result
    else:
        updated_results = pd.concat([results, new_result], ignore_index=True)

    if updated_results.duplicated(["configuration_id", "fold"]).any():
        raise ValueError("The checkpoint update would create a duplicate configuration-fold row.")

    updated_results = (
        updated_results
        .sort_values(["configuration_id", "fold"])
        .reset_index(drop=True)
    )

    checkpoint_path.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = checkpoint_path.with_name(checkpoint_path.name + ".tmp")

    updated_results.to_parquet(temporary_path, index=False)
    os.replace(temporary_path, checkpoint_path)

    return updated_results