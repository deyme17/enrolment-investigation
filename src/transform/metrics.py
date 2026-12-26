from __future__ import annotations

import pandas as pd

from src.constants import INFOCURSOS_HEADLINE_CATEGORIES, SUPPRESSION_THRESHOLD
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
        series = pd.to_numeric(out[col], errors="coerce").astype("Int64")
        mask = ((series > 0) & (series < threshold)).fillna(False).astype(bool)
        suppressed |= mask
        out[col] = series.mask(mask)

    out["is_suppressed"] = suppressed
    return out


def suppress_cna_admissions(df: pd.DataFrame) -> pd.DataFrame:
    """Keep course totals; hide the last-placed score when there are 1-4 placements."""
    out = df.copy()
    small = ((out["placements"] > 0) & (out["placements"] < SUPPRESSION_THRESHOLD)).fillna(False)
    hidden = small.astype(bool) & out["last_placed_score"].notna()
    out["last_placed_score"] = out["last_placed_score"].mask(hidden)
    out["is_suppressed"] = hidden
    return out


def suppress_pdf_subgroups(df: pd.DataFrame) -> pd.DataFrame:
    """Keep course totals; hide small subgroups, their complements and small-group means."""
    subgroup_cols = [
        "placed_first_option",
        "candidates_male",
        "candidates_female",
        "placed_male",
        "placed_female",
    ]
    out = apply_small_cell_suppression(df, subgroup_cols)

    # male + female = total, so one hidden value can be recovered from the other
    for measure in ("candidates", "placed"):
        pair = [f"{measure}_male", f"{measure}_female"]
        hidden = (out[pair].isna() & df[pair].notna()).any(axis=1)
        for col in pair:
            out[col] = out[col].mask(hidden)

    small = ((df["placed"] > 0) & (df["placed"] < SUPPRESSION_THRESHOLD)).fillna(False)
    hidden_mean = small.astype(bool) & df["mean_placed_score"].notna()
    out["mean_placed_score"] = out["mean_placed_score"].mask(hidden_mean)
    out["is_suppressed"] = out["is_suppressed"] | hidden_mean
    return out


def suppress_shares(
    df: pd.DataFrame,
    threshold: int = SUPPRESSION_THRESHOLD,
) -> pd.DataFrame:
    """
    Mask shares whose implied count is 1-4, one (inst, course, indicator, window) at a time.
    Shares add to 100%, so more cells are hidden until the masked group holds at least
    two categories and `threshold` students. Expects a `cohort_n` column, which is dropped.
    """
    out = df.copy()
    out["is_suppressed"] = False
    key = ["inst_code", "course_code", "indicator_name", "cohort_window"]
    
    for _, group in out.groupby(key):
        total = group["cohort_n"].iloc[0]
        counts = (group["share_pct"] * total / 100).round()
        hide = list(counts[(counts > 0) & (counts < threshold)].index)

        if total < threshold:
            hide = list(group.index)
        elif hide:
            others = counts.drop(hide)
            others = others[others > 0].sort_values()
            headline = group.loc[others.index, "category"].isin(INFOCURSOS_HEADLINE_CATEGORIES)
            for idx in [*others[~headline].index, *others[headline].index]:
                if len(hide) >= 2 and counts[hide].sum() >= threshold:
                    break
                hide.append(idx)
        out.loc[hide, "is_suppressed"] = True
    out.loc[out["is_suppressed"], "share_pct"] = float("nan")
    return out.drop(columns="cohort_n")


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
