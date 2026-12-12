import json
import pandas as pd

from src.retailflow.ingestion.ingestion_pipeline import (run_csv_ingestion)

def test_run_csv_ingestion_successfully(tmp_path):
    # Arrange
    source_file = tmp_path / "retail.csv"

    source_file.write_text(
        "transaction_id,quantity,unit_price\n"
        "TXN-001,2,150.00\n"
        "TXN-002,1,250.00\n",
        encoding="utf-8",
    )

    metadata_dir = tmp_path / "metadata"
    log_file = tmp_path / "logs" / "retailflow.log"

    # Act
    dataframe, metadata = run_csv_ingestion(
        source_path=source_file,
        metadata_dir=metadata_dir,
        log_file=log_file,
    )

    # Assert
    assert isinstance(dataframe, pd.DataFrame)
    assert len(dataframe) == 2

    assert metadata.source_file == "retail.csv"
    assert metadata.row_count == 2
    assert metadata.column_count == 3
    assert metadata.status == "success"

    metadata_file = metadata_dir / "retail_metadata.json"

    assert metadata_file.exists()
    assert log_file.exists()

    with metadata_file.open(encoding="utf-8") as file:
        saved_metadata = json.load(file)

    assert saved_metadata["row_count"] == 2
    assert saved_metadata["status"] == "success"
