from __future__ import annotations

import re
from pathlib import Path

import pandas as pd
from pypdf import PdfReader

from constants import (
    COURSE_PATTERN,
    FEMALE_PATTERN,
    FIRST_PREFERENCE_PATTERN,
    INSTITUTION_PATTERN,
    MALE_PATTERN,
    MEAN_GRADE_PATTERN,
    PROCESSED_FLOAT_COLS,
    PROCESSED_INT_COLS,
    PROCESSED_TEXT_COLS,
    PROCESSED_UNIQUE_KEY,
    TOTAL_PATTERN,
    YEAR_PATTERN,
)
from src.validate.checks import assert_unique_key


def parse_dges_phase1_pdf(pdf_path: Path | str) -> pd.DataFrame:
    """Extract aggregate Phase 1 CNA metrics from a DGES ec{YY}_f{P}_{code}.pdf file."""
    path = Path(pdf_path)
    reader = PdfReader(path)
    text = "\n".join(page.extract_text() for page in reader.pages)

    year_match = re.search(YEAR_PATTERN, text)
    inst_match = re.search(INSTITUTION_PATTERN, text)
    course_match = re.search(COURSE_PATTERN, text)
    first_pref_match = re.search(FIRST_PREFERENCE_PATTERN, text)
    total_match = re.search(TOTAL_PATTERN, text)
    mean_grade_match = re.search(MEAN_GRADE_PATTERN, text)
    male_match = re.search(MALE_PATTERN, text)
    female_match = re.search(FEMALE_PATTERN, text)

    year = int(year_match.group(1)) if year_match else None
    academic_year = f"{year}/{str(year + 1)[-2:]}" if year else pd.NA
    phase = int(year_match.group(2)) if year_match else 1

    row = {
        "source_file": path.name,
        "academic_year": academic_year,
        "phase": phase,
        "inst_code": inst_match.group(1).strip() if inst_match else pd.NA,
        "course_code": course_match.group(1).strip() if course_match else pd.NA,
        "candidates": int(total_match.group(1)) if total_match else pd.NA,
        "placed": int(total_match.group(2)) if total_match else pd.NA,
        "candidates_first_option": int(first_pref_match.group(1)) if first_pref_match else pd.NA,
        "placed_first_option": int(first_pref_match.group(2)) if first_pref_match else pd.NA,
        "candidates_male": int(male_match.group(1)) if male_match else pd.NA,
        "placed_male": int(male_match.group(2)) if male_match else pd.NA,
        "candidates_female": int(female_match.group(1)) if female_match else pd.NA,
        "placed_female": int(female_match.group(2)) if female_match else pd.NA,
        "mean_placed_score": float(mean_grade_match.group(1)) if mean_grade_match else pd.NA,
    }

    df = pd.DataFrame([row])

    for col in PROCESSED_TEXT_COLS:
        df[col] = df[col].astype("string")
    for col in PROCESSED_INT_COLS:
        df[col] = pd.to_numeric(df[col], errors="coerce").astype("Int64")
    for col in PROCESSED_FLOAT_COLS:
        df[col] = pd.to_numeric(df[col], errors="coerce").astype("Float64")
    assert_unique_key(df, PROCESSED_UNIQUE_KEY)

    return df
