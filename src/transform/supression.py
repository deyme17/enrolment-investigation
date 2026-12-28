from __future__ import annotations

import pandas as pd

from src.constants import INFOCURSOS_HEADLINE_CATEGORIES, SUPPRESSION_THRESHOLD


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
        male_col, female_col = f"{measure}_male", f"{measure}_female"
        if male_col not in out.columns or female_col not in out.columns:
            continue
        mask_pair = out[male_col].isna() | out[female_col].isna()
        out.loc[mask_pair, [male_col, female_col]] = pd.NA
        out.loc[mask_pair, "is_suppressed"] = True

    small = ((out["placed"] > 0) & (out["placed"] < SUPPRESSION_THRESHOLD)).fillna(False)
    hidden_mean = small.astype(bool) & out["mean_placed_score"].notna()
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
