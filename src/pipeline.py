from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

from src.io.dges_summary import load_dges_summary
from src.io.infocursos import load_infocursos_sheet
from src.io.registry import audit_availability, load_registry
from src.transform.metrics import (
    apply_small_cell_suppression,
    compute_cna_phase_metrics,
)

PROCESSED_DIR = Path("data/processed")

COMPRESSION_COUNT_COLS = ["first_preferences", "total_applications", "placements"]
TARGET_INST_CODES = {"3243", "3053", "3118"}  # UPTomar/ESTA, IPCB, ISEL
INFOCURSOS_SHEETS_SLUGS = [
    ("Formas Ingresso", "infocursos_entry_routes"),
    ("Situacao Apos 1 Ano", "infocursos_after_1y"),
]


def run_pipeline(
    registry_path: Path = Path("docs/sources.csv"),
    dges_summary_path: Path = Path("data/raw/dges/dges_guide_L143_summary_transcribed.csv"),
    infocursos_path: Path = Path("data/raw/infocursos/Infocursos_2025.xlsx"),
    output_dir: Path = PROCESSED_DIR,
) -> dict:
    for path in (registry_path, dges_summary_path, infocursos_path):
        if not path.is_file():
            raise FileNotFoundError(f"File not found: {path}")
        
    output_dir.mkdir(parents=True, exist_ok=True)
    manifest: dict = {
        "run_at_utc": datetime.now(timezone.utc).isoformat(),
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
        infocursos_path=args.infocursos,
        output_dir=args.out,
    )

    print(json.dumps(result, indent=2))
