from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path

import pandas as pd

from src.constants import (
    CNA_OUTPUT_COLS,
    INFOCURSOS_SHEETS_SLUGS,
    INFOCURSOS_WORKBOOKS,
    PROCESSED_DIR,
    PROCESSED_UNIQUE_KEY,
    TARGET_COURSES,
    TARGET_INST_CODES,
)
from src.io.dges_pdf import parse_dges_pdf
from src.io.dges_summary import load_dges_summary
from src.io.infocursos import load_infocursos_sheet, to_indicator_rows
from src.io.ipt import load_curriculum, load_registrations
from src.io.registry import audit_availability, load_registry
from src.transform.metrics import compute_cna_phase_metrics
from src.transform.supression import (
    suppress_cna_admissions,
    suppress_pdf_subgroups,
    suppress_shares,
)
from src.validate.checks import assert_unique_key


def _write(df: pd.DataFrame, output_dir: Path, name: str, manifest: dict) -> None:
    """Write one table as both parquet and CSV and record it in the manifest."""
    df.to_parquet(output_dir / f"{name}.parquet", index=False)
    df.to_csv(output_dir / f"{name}.csv", index=False)
    manifest["outputs"][name] = {"rows": len(df)}
    if "is_suppressed" in df:
        manifest["outputs"][name]["suppressed_rows"] = int(df["is_suppressed"].sum())


def run_pipeline(
    registry_path: Path = Path("docs/sources.csv"),
    raw_dir: Path = Path("data/raw"),
    output_dir: Path = PROCESSED_DIR,
) -> dict:
    output_dir.mkdir(parents=True, exist_ok=True)
    manifest: dict = {"run_at_utc": datetime.now(UTC).isoformat(), "outputs": {}}

    # registry
    registry = load_registry(registry_path)
    availability = audit_availability(registry)
    availability.to_csv(output_dir / "source_availability.csv", index=False)
    manifest["missing_sources"] = availability.loc[~availability["available_locally"], "source_id"].tolist()

    # cna admissions
    cna = pd.concat(
        [load_dges_summary(p) for p in sorted((raw_dir / "dges").glob("*_transcribed.csv"))],
        ignore_index=True,
    )
    assert_unique_key(cna, PROCESSED_UNIQUE_KEY)
    cna = suppress_cna_admissions(cna)
    cna = compute_cna_phase_metrics(cna)[CNA_OUTPUT_COLS]
    _write(cna, output_dir, "cna_admissions", manifest)

    # dges
    pdfs = pd.concat(
        [parse_dges_pdf(p) for p in sorted((raw_dir / "dges").glob("ec*.pdf"))],
        ignore_index=True,
    )
    assert_unique_key(pdfs, PROCESSED_UNIQUE_KEY)
    pdfs = suppress_pdf_subgroups(pdfs)
    _write(pdfs, output_dir, "dges_pdf_breakdown", manifest)

    # infocursos
    frames = []
    for workbook in INFOCURSOS_WORKBOOKS:
        for sheet, _ in INFOCURSOS_SHEETS_SLUGS:
            loaded = load_infocursos_sheet(raw_dir / "infocursos" / workbook, sheet, inst_codes=TARGET_INST_CODES)
            wanted = [k in TARGET_COURSES for k in zip(loaded["unit_code"], loaded["course_code"], strict=False)]
            frames.append(to_indicator_rows(loaded[wanted]))
    indicators = suppress_shares(pd.concat(frames, ignore_index=True))
    assert_unique_key(
        indicators,
        ["inst_code", "course_code", "indicator_name", "cohort_window", "category"],
    )
    _write(indicators, output_dir, "infocursos_indicators", manifest)

    # ipt report and study plans
    registrations = load_registrations(raw_dir / "ipt" / "registrations_transcribed.csv")
    _write(registrations, output_dir, "registrations_gap", manifest)
    curriculum = load_curriculum(raw_dir / "ipt" / "itm_curriculum_transcribed.csv")
    _write(curriculum, output_dir, "itm_curriculum_plans", manifest)

    # save manifest
    manifest_path = output_dir / "pipeline_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return manifest


# main section
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Run the data processing pipeline.")
    parser.add_argument(
        "--registry",
        type=Path,
        default=Path("docs/sources.csv"),
        help="Path to the source registry CSV.",
    )
    parser.add_argument(
        "--raw",
        type=Path,
        default=Path("data/raw"),
        help="Path to the raw directory.",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=PROCESSED_DIR,
        help="Output directory for processed files.",
    )
    args = parser.parse_args()

    result = run_pipeline(
        registry_path=args.registry,
        raw_dir=args.raw,
        output_dir=args.out,
    )

    print(json.dumps(result, indent=2))
