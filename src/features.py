from __future__ import annotations
import numpy as np
import pandas as pd
import ast 
import re

def unit_overlaps_interval(
    unit_young_ma: float,
    unit_old_ma: float,
    interval_young_ma: float,
    interval_old_ma: float,
) -> bool:
    """Return True if a geologic unit overlaps a target interval.

    Ages are given in Ma. The function uses strict overlap, so a unit that only
    touches an interval boundary is not counted as overlapping.
    """
    if pd.isna(unit_young_ma) or pd.isna(unit_old_ma):
        return False

    unit_young_ma = float(unit_young_ma)
    unit_old_ma = float(unit_old_ma)

    return (
        unit_old_ma > interval_young_ma
        and unit_young_ma < interval_old_ma
    )

def extract_lith_ids(value):
    """Return unique Macrostrat lithology IDs from a list-like field."""
    if value is None or value is pd.NA:
        return []

    if isinstance(value, (float, np.floating)) and pd.isna(value):
        return []

    if isinstance(value, str):
        value = value.strip()

        if not value:
            return []

        try:
            value = ast.literal_eval(value)
        except (ValueError, SyntaxError):
            value = re.findall(r"\d+", value)

    if isinstance(value, np.ndarray):
        value = value.tolist()

    if isinstance(value, (list, tuple, set)):
        lith_ids = []

        for item in value:
            lith_ids.extend(extract_lith_ids(item))

        return sorted(set(lith_ids))

    numeric_value = float(value)

    if not numeric_value.is_integer():
        raise ValueError(
            f"Non-integer Macrostrat lithology ID: {value!r}"
        )

    return [int(numeric_value)]

def create_lithology_frequency_summary(
    cell_lithology_long: pd.DataFrame,
    column: str,
    n_macrostrat_cells: int,
    n_all_cells: int,
) -> pd.DataFrame:
    """
    Summarize how many unique grid cells contain each lithology value.

    Each value is counted at most once per cell.
    """
    required_columns = {"cell_id", column}
    missing_columns = required_columns.difference(
        cell_lithology_long.columns
    )

    if missing_columns:
        raise ValueError(
            "cell_lithology_long is missing required columns: "
            f"{sorted(missing_columns)}"
        )

    if n_macrostrat_cells <= 0:
        raise ValueError(
            "n_macrostrat_cells must be greater than zero."
        )

    if n_all_cells <= 0:
        raise ValueError(
            "n_all_cells must be greater than zero."
        )

    if n_macrostrat_cells > n_all_cells:
        raise ValueError(
            "n_macrostrat_cells cannot exceed n_all_cells."
        )

    values = (
        cell_lithology_long[["cell_id", column]]
        .dropna(subset=[column])
        .copy()
    )

    values[column] = values[column].astype(str).str.strip()
    values = values.loc[values[column].ne("")]

    values = values.drop_duplicates(
        ["cell_id", column]
    )

    summary = (
        values
        .groupby(column, as_index=False)
        .agg(n_cells=("cell_id", "nunique"))
    )

    summary["share_macrostrat_cells"] = (
        summary["n_cells"] / n_macrostrat_cells
    )

    summary["share_all_cells"] = (
        summary["n_cells"] / n_all_cells
    )

    return (
        summary
        .sort_values(
            ["n_cells", column],
            ascending=[False, True],
        )
        .reset_index(drop=True)
    )

def assign_column_role(
    column_name,
    identifier_column,
    target_column,
    target_derived_columns,
    grid_metadata_columns,
    spatial_predictor_candidate_columns,
    geological_numeric_columns,
    geological_binary_columns,
    geological_categorical_columns,
):
    """Return the primary modeling role assigned to a dataset column."""

    if column_name == identifier_column:
        return "identifier"

    if column_name == target_column:
        return "response"

    if column_name in target_derived_columns:
        return "target-derived exclusion"

    if column_name in geological_numeric_columns:
        return "geological numeric candidate"

    if column_name in geological_binary_columns:
        return "geological binary candidate"

    if column_name in geological_categorical_columns:
        return "geological categorical candidate"

    if column_name in spatial_predictor_candidate_columns:
        return "spatial metadata / predictor candidate"

    if column_name in grid_metadata_columns:
        return "grid metadata"

    return "unassigned"