from __future__ import annotations
import numpy as np
import pandas as pd
from sklearn.neighbors import BallTree

EARTH_RADIUS_KM = 6371.0088

def get_top_cell_ids(
    data: pd.DataFrame,
    percentile_column: str,
    top_share: float,
    identifier_column: str = "cell_id",
) -> set:
    """Return identifiers for the highest-ranked share of rows."""
    if not 0 < top_share < 1:
        raise ValueError("top_share must be between 0 and 1.")

    required_columns = {identifier_column, percentile_column}
    missing_columns = required_columns.difference(data.columns)
    if missing_columns:
        raise ValueError(f"Missing required columns: {sorted(missing_columns)}")

    n_top_cells = int(np.ceil(len(data) * top_share))

    return set(data.nlargest(n_top_cells, percentile_column)[identifier_column])

def summarize_candidate_group(
    data: pd.DataFrame,
    group_name: str,
    production_score_column: str,
    diagnostic_score_column: str,
    production_percentile_column: str,
    diagnostic_percentile_column: str,
    absolute_percentile_difference_column: str,
) -> dict:
    """Summarize scores and ranks for one candidate group."""
    return {
        "group": group_name,
        "cells": len(data),
        "median_production_score": data[production_score_column].median(),
        "median_diagnostic_score": data[diagnostic_score_column].median(),
        "median_production_percentile": data[production_percentile_column].median(),
        "median_diagnostic_percentile": data[diagnostic_percentile_column].median(),
        "minimum_production_percentile": data[production_percentile_column].min(),
        "minimum_diagnostic_percentile": data[diagnostic_percentile_column].min(),
        "median_absolute_percentile_difference": data[absolute_percentile_difference_column].median(),
        "mean_absolute_percentile_difference": data[absolute_percentile_difference_column].mean(),
    }


def add_nearest_positive_distances(
    background_cells: pd.DataFrame,
    positive_cells: pd.DataFrame,
    identifier_column: str = "cell_id",
    latitude_column: str = "centroid_lat",
    longitude_column: str = "centroid_lng",
    nearest_positive_id_column: str = "nearest_positive_cell_id",
    distance_column: str = "nearest_positive_distance_km",
) -> pd.DataFrame:
    """Add nearest-positive-cell ID and haversine distance to background cells."""
    required_columns = {
        identifier_column,
        latitude_column,
        longitude_column,
    }

    missing_background_columns = required_columns.difference(background_cells.columns)
    missing_positive_columns = required_columns.difference(positive_cells.columns)

    if missing_background_columns:
        raise ValueError(
            f"Background cells are missing columns: {sorted(missing_background_columns)}"
        )

    if missing_positive_columns:
        raise ValueError(
            f"Positive cells are missing columns: {sorted(missing_positive_columns)}"
        )

    if len(positive_cells) == 0:
        raise ValueError("At least one positive reference cell is required.")

    result = background_cells.copy()

    positive_coordinates_radians = np.radians(
        positive_cells[[latitude_column, longitude_column]].to_numpy()
    )

    background_coordinates_radians = np.radians(
        result[[latitude_column, longitude_column]].to_numpy()
    )

    positive_tree = BallTree(positive_coordinates_radians, metric="haversine")

    nearest_distances_radians, nearest_positive_indices = positive_tree.query(
        background_coordinates_radians,
        k=1,
    )

    nearest_positive_rows = positive_cells.iloc[
        nearest_positive_indices[:, 0]
    ].reset_index(drop=True)

    result[nearest_positive_id_column] = nearest_positive_rows[
        identifier_column
    ].to_numpy()

    result[distance_column] = nearest_distances_radians[:, 0] * EARTH_RADIUS_KM

    return result


def summarize_distance_group(
    data: pd.DataFrame,
    group_name: str,
    distance_column: str = "nearest_positive_distance_km",
) -> dict:
    """Summarize nearest-positive-cell distances for one candidate group."""
    if distance_column not in data.columns:
        raise ValueError(f"Missing distance column: {distance_column}")

    distances = data[distance_column]

    return {
        "group": group_name,
        "cells": len(data),
        "minimum_distance_km": distances.min(),
        "median_distance_km": distances.median(),
        "mean_distance_km": distances.mean(),
        "maximum_distance_km": distances.max(),
        "share_within_25_km": distances.le(25).mean(),
        "share_within_50_km": distances.le(50).mean(),
        "share_within_100_km": distances.le(100).mean(),
    }