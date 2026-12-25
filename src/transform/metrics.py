from __future__ import annotations

import pandas as pd

from src.constants import SUPPRESSION_THRESHOLD
from src.validate.checks import safe_ratio


def apply_small_cell_suppression(
    df: pd.DataFrame,
    count_cols: list[str],
    threshold: int = SUPPRESSION_THRESHOLD,
) -> pd.DataFrame:
    """Mask counts strictly below threshold (0 < N < 5) to prevent re-identification."""
    out = df.copy()
    suppressed = pd.Series(False, index=out.index)

    for col in count_cols:
        if col not in out.columns:
            continue
        series = pd.to_numeric(out[col], errors="coerce")
        mask = series.notna() & (series > 0) & (series < threshold)
        suppressed |= mask
        out[col] = series.mask(mask, pd.NA).astype("Int64")

    out["is_suppressed"] = suppressed
    return out


def compute_cna_phase_metrics(df: pd.DataFrame) -> pd.DataFrame:
    """Compute per-phase CNA indicators without summing phases as distinct individuals."""
    out = df.copy()
    places = pd.to_numeric(df["places"], errors="coerce").astype("Float64")
    placements = pd.to_numeric(df["placements"], errors="coerce").astype("Float64")
    first_prefs = pd.to_numeric(df["first_preferences"], errors="coerce").astype("Float64")
    total_apps = pd.to_numeric(df["total_applications"], errors="coerce").astype("Float64")

    out["placement_to_place_ratio"] = safe_ratio(placements, places)
    out["first_pref_to_place_ratio"] = safe_ratio(first_prefs, places)
    out["first_pref_share_of_apps"] = safe_ratio(first_prefs, total_apps)
    out["unfilled_places"] = (places - placements).astype("Int64")
    return out


def compute_route_shares(
    df: pd.DataFrame,
    route_cols: list[str],
    total_col: str,
) -> pd.DataFrame:
    """Compute entry-route shares (Q5) with zero-denominator protection."""
    out = df.copy()
    total = pd.to_numeric(out[total_col], errors="coerce").astype("Float64")
    for col in route_cols:
        if col not in out:
            continue
        route = pd.to_numeric(out[col], errors="coerce").astype("Float64")
        out[f"{col}_share"] = safe_ratio(route, total)
    return out


def compute_one_year_not_enrolled_share(
    df: pd.DataFrame,
    not_enrolled_col: str,
    cohort_total_col: str,
) -> pd.DataFrame:
    """Compute the Q6 indicator: not enrolled in national higher education one year later."""
    out = df.copy()
    not_enrolled = pd.to_numeric(df[not_enrolled_col], errors="coerce").astype("Float64")
    cohort_total = pd.to_numeric(df[cohort_total_col], errors="coerce").astype("Float64")
    out["not_enrolled_national_he_1y_share"] = safe_ratio(not_enrolled, cohort_total)
    return out

