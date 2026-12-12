import json
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd


@dataclass
class IngestionMetadata:
    source_file: str
    ingested_at: str
    row_count: int
    column_count: int
    status: str


def create_ingestion_metadata(
    file_path: str | Path,
    dataframe: pd.DataFrame,
) -> IngestionMetadata:
    """Generate metadata for a successfully ingested CSV."""

    path = Path(file_path)

    return IngestionMetadata(
        source_file=path.name,
        ingested_at=datetime.now(timezone.utc).isoformat(),
        row_count=len(dataframe),
        column_count=len(dataframe.columns),
        status="success",
    )


def save_metadata(
    metadata: IngestionMetadata,
    output_path: str | Path,
) -> Path:
    """Save ingestion metadata as a JSON file."""

    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as file:
        json.dump(asdict(metadata), file, indent=4)

    return path
