from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path

import pandas as pd

from src.constants import (
    COMPRESSION_COUNT_COLS,
    INFOCURSOS_SHEETS_SLUGS,
    PROCESSED_DIR,
    PROCESSED_UNIQUE_KEY,
    TARGET_INST_CODES,
)
from src.io.dges_pdf import parse_dges_phase1_pdf
from src.io.dges_summary import load_dges_summary
from src.io.infocursos import load_infocursos_sheet
from src.io.registry import audit_availability, load_registry
from src.transform.metrics import (
    apply_small_cell_suppression,
    compute_cna_phase_metrics,
)
from src.validate.checks import assert_unique_key


def run_pipeline(
    registry_path: Path = Path("docs/sources.csv"),
    dges_summary_path: Path = Path("data/raw/dges/dges_guide_L143_summary_transcribed.csv"),
    dges_pdf_dir: Path = Path("data/raw/dges"),
    infocursos_path: Path = Path("data/raw/infocursos/Infocursos_2025.xlsx"),
    output_dir: Path = PROCESSED_DIR,
) -> dict:
    for path in (registry_path, dges_summary_path, infocursos_path):
        if not path.is_file():
            raise FileNotFoundError(f"File not found: {path}")

    output_dir.mkdir(parents=True, exist_ok=True)
    manifest: dict = {
        "run_at_utc": datetime.now(UTC).isoformat(),
        "outputs": {},
        "missing_sources": [],
    }

    # registry
    registry = load_registry(registry_path)
    availability = audit_availability(registry)
    availability.to_csv(output_dir / "source_availability.csv", index=False)
    manifest["missing_sources"] = availability.loc[
        ~availability["available_locally"], "source_id"
    ].tolist()

    # dges
    dges = load_dges_summary(dges_summary_path)
    dges = compute_cna_phase_metrics(dges)
    dges = apply_small_cell_suppression(dges, count_cols=COMPRESSION_COUNT_COLS)
    dges_out_path = output_dir / "dges_summary_metrics.parquet"
    dges.to_csv(dges_out_path, index=False)
    manifest["outputs"]["dges_summary_metrics"] = {
        "path": str(dges_out_path),
        "rows": int(len(dges)),
        "suppressed_rows": int(dges["is_suppressed"].sum()),
    }

    # dges phase 1 pdfs
    pdf_paths = sorted(dges_pdf_dir.glob("ec*.pdf")) if dges_pdf_dir.is_dir() else []
    if pdf_paths:
        pdf_frames = [parse_dges_phase1_pdf(p) for p in pdf_paths]
        dges_pdfs = pd.concat(pdf_frames, ignore_index=True)
        assert_unique_key(dges_pdfs, PROCESSED_UNIQUE_KEY)
        pdf_out_path = output_dir / "dges_phase1_pdfs.parquet"
        dges_pdfs.to_parquet(pdf_out_path, index=False)
        manifest["outputs"]["dges_phase1_pdfs"] = {
            "path": str(pdf_out_path),
            "rows": int(len(dges_pdfs)),
            "files_parsed": [p.name for p in pdf_paths],
        }

    # infocursos
    for sheet, slug in INFOCURSOS_SHEETS_SLUGS:
        infocursos_sheet = load_infocursos_sheet(
            infocursos_path, sheet_name=sheet, inst_codes=TARGET_INST_CODES,
        )
        infocursos_out_path = output_dir / f"{slug}.parquet"
        infocursos_sheet.to_parquet(infocursos_out_path, index=False)
        manifest["outputs"][slug] = {
            "path": str(infocursos_out_path),
            "rows": int(len(infocursos_sheet)),
        }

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
        "--dges",
        type=Path,
        default=Path("data/raw/dges/dges_guide_L143_summary_transcribed.csv"),
        help="Path to the transcribed DGES summary CSV.",
    )
    parser.add_argument(
        "--dges-pdf-dir",
        type=Path,
        default=Path("data/raw/dges"),
        help="Directory containing DGES ec*.pdf files.",
    )
    parser.add_argument(
        "--infocursos",
        type=Path,
        default=Path("data/raw/infocursos/Infocursos_2025.xlsx"),
        help="Path to the Infocursos Excel file.",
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
        dges_summary_path=args.dges,
        dges_pdf_dir=args.dges_pdf_dir,
        infocursos_path=args.infocursos,
        output_dir=args.out,
    )

    print(json.dumps(result, indent=2))
