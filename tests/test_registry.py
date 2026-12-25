from pathlib import Path

import pandas as pd
import pytest
from src.io.registry import audit_availability, get_source, load_registry, resolve_raw_file


def test_registry_loads_and_enforces_unique_source_id(tmp_path: Path):
    csv_path = tmp_path / "sources.csv"
    csv_path.write_text(
        "source_id,publisher,title,url,retrieval_date,observation_period,file_or_table,programme_scope,notes_and_reuse\n"
        "SRC-01,DGES,Test,https://example.com,2026-12-24,2023/24,ec23.pdf,course (3243/L143),ok\n",
        encoding="utf-8",
    )
    df = load_registry(csv_path)
    assert df["source_id"].dtype == "string"
    entry = get_source(df, "SRC-01")
    assert entry.publisher == "DGES"

    dup_path = tmp_path / "dup.csv"
    dup_path.write_text(
        "source_id,publisher,title,url,retrieval_date,observation_period,file_or_table,programme_scope,notes_and_reuse\n"
        "SRC-01,DGES,Test,https://example.com,2026-12-24,2023/24,ec23.pdf,course (3243/L143),ok\n"
        "SRC-01,DGES,Test2,https://example.com,2026-12-24,2024/25,ec24.pdf,course (3243/L143),ok\n",
        encoding="utf-8",
    )
    with pytest.raises(AssertionError):
        load_registry(dup_path)


def test_resolve_and_audit_availability(tmp_path: Path):
    raw_dir = tmp_path / "raw"
    raw_dir.mkdir()
    (raw_dir / "ec23_f1_3243L143.pdf").write_bytes(b"%PDF-1.4")

    df = pd.DataFrame(
        [
            {
                "source_id": "SRC-02",
                "publisher": "DGES",
                "title": "EC23",
                "url": "https://example.com",
                "retrieval_date": "2026-12-24",
                "observation_period": "2023/24",
                "file_or_table": "ec23_f1_3243L143.pdf",
                "programme_scope": "course (3243/L143)",
                "notes_and_reuse": "ok",
            },
            {
                "source_id": "SRC-16",
                "publisher": "DGES",
                "title": "EC25",
                "url": "https://example.com",
                "retrieval_date": "2026-12-24",
                "observation_period": "2025/26",
                "file_or_table": "ec25_f1_3118L052.pdf",
                "programme_scope": "course (3118/L052)",
                "notes_and_reuse": "missing locally",
            },
        ]
    )

    assert resolve_raw_file(df, "SRC-02", raw_roots=[raw_dir]) is not None
    assert resolve_raw_file(df, "SRC-16", raw_roots=[raw_dir]) is None

    audit = audit_availability(df, raw_roots=[raw_dir])
    assert audit.loc[audit["source_id"] == "SRC-02", "available_locally"].iloc[0]
    assert not audit.loc[audit["source_id"] == "SRC-16", "available_locally"].iloc[0]
