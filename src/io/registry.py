from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pandas as pd

REQUIRED_COLUMNS = [
    "source_id",
    "publisher",
    "title",
    "url",
    "retrieval_date",
    "observation_period",
    "file_or_table",
    "programme_scope",
    "notes_and_reuse",
]

TEXT_COLUMNS = [
    "source_id",
    "publisher",
    "title",
    "url",
    "retrieval_date",
    "observation_period",
    "file_or_table",
    "programme_scope",
    "notes_and_reuse",
]


@dataclass(frozen=True)
class SourceEntry:
    source_id: str
    publisher: str
    title: str
    url: str
    retrieval_date: str
    observation_period: str
    file_or_table: str
    programme_scope: str
    notes_and_reuse: str


def load_registry(csv_path: Path | str = Path("docs/sources.csv")) -> pd.DataFrame:
    """Load sources.csv with all identifier/metadata columns preserved as text."""
    path = Path(csv_path)
    df = pd.read_csv(path, dtype={col: "string" for col in TEXT_COLUMNS})

    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(f"sources.csv missing required columns: {missing}")

    df["source_id"] = df["source_id"].str.strip()
    if df["source_id"].isna().any() or (df["source_id"] == "").any():
        raise ValueError("sources.csv contains blank or missing source_id values")

    dupes = df[df.duplicated(subset=["source_id"], keep=False)]["source_id"].tolist()
    if dupes:
        raise AssertionError(f"Duplicate source_id rows in registry: {sorted(set(dupes))}")

    return df


def get_source(registry: pd.DataFrame, source_id: str) -> SourceEntry:
    """Fetch a single registry entry by source_id."""
    matches = registry[registry["source_id"] == source_id.strip()]
    if len(matches) != 1:
        raise KeyError(f"Expected exactly 1 row for source_id={source_id!r}, got {len(matches)}")
    row = matches.iloc[0]
    return SourceEntry(*(str(row[col]) for col in REQUIRED_COLUMNS))


def resolve_raw_file(
    registry: pd.DataFrame,
    source_id: str,
    raw_roots: list[Path] | None = None,
) -> Path | None:
    """Return the first existing local path for a source's file_or_table, or None."""
    entry = get_source(registry, source_id)
    roots = raw_roots or [
        Path("data/raw"),
        Path("data/raw/dges"),
        Path("data/raw/infocursos"),
        Path("data/raw/ipt"),
        Path("."),
    ]
    filename = Path(entry.file_or_table).name
    for root in roots:
        candidate = root / filename
        if candidate.exists():
            return candidate
    return None


def audit_availability(
    registry: pd.DataFrame,
    raw_roots: list[Path] | None = None,
) -> pd.DataFrame:
    """Return a status table showing which registered sources exist locally."""
    rows = []
    for _, row in registry.iterrows():
        sid = str(row["source_id"])
        resolved = resolve_raw_file(registry, sid, raw_roots=raw_roots)
        rows.append(
            {
                "source_id": sid,
                "programme_scope": row["programme_scope"],
                "observation_period": row["observation_period"],
                "file_or_table": row["file_or_table"],
                "available_locally": resolved is not None,
                "resolved_path": str(resolved) if resolved else "",
            }
        )
    return pd.DataFrame(rows)
