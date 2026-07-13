from __future__ import annotations
import pandas as pd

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
