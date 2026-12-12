import json
from datetime import datetime

import pandas as pd

from src.retailflow.ingestion.ingestion_metadata import (
    create_ingestion_metadata,
    save_metadata,
)

def test_create_ingestion_metadata(tmp_path):
    csv_file = tmp_path / "retail.csv"

    dataframe = pd.DataFrame({
        "transaction_id": ["TXN-001", "TXN-002"],
        "quantity": [2, 1],
    })

    metadata = create_ingestion_metadata(
        csv_file,
        dataframe,
    )

    assert metadata.source_file == "retail.csv"
    assert metadata.row_count == 2
    assert metadata.column_count == 2
    assert metadata.status == "success"

    timestamp = datetime.fromisoformat(metadata.ingested_at)
    assert timestamp.utcoffset().total_seconds() == 0


def test_save_metadata_as_json(tmp_path):
    dataframe = pd.DataFrame({
        "transaction_id": ["TXN-001"],
        "quantity": [2],
    })

    metadata = create_ingestion_metadata(
        "retail.csv",
        dataframe,
    )

    output_file = tmp_path / "metadata" / "retail.json"

    saved_path = save_metadata(
        metadata,
        output_file,
    )

    assert saved_path.exists()

    with saved_path.open(encoding="utf-8") as file:
        saved_data = json.load(file)

    assert saved_data["source_file"] == "retail.csv"
    assert saved_data["row_count"] == 1
    assert saved_data["column_count"] == 2
    assert saved_data["status"] == "success"
