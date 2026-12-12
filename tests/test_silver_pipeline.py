import pandas as pd
import pytest
from src.retailflow.transformation.silver_pipeline import (run_silver_pipeline)


def create_source_csv(path):
    dataframe = pd.DataFrame({
        "transaction_id": ["TXN-001", "TXN-002"],
        "transaction_date": [
            "2026-12-01 08:15:00",
            "2026-12-01 09:30:00",
        ],
        "customer_id": ["CUST-001", "CUST-002"],
        "product_id": ["PROD-001", "PROD-002"],
        "quantity": ["2", "1"],
        "unit_price": ["150.00", "250.00"],
        "store_id": ["STORE-001", "STORE-002"],
        "payment_method": ["Cash", "Card"],
    })

    dataframe.to_csv(path, index=False)


def test_silver_pipeline_successfully(tmp_path):
    # Arrange
    source = tmp_path / "retail.csv"
    create_source_csv(source)

    output = tmp_path / "silver" / "retail_silver.csv"
    metadata_dir = tmp_path / "metadata"
    log_file = tmp_path / "logs" / "pipeline.log"

    # Act
    silver_data = run_silver_pipeline(
        source_path=source,
        output_path=output,
        metadata_dir=metadata_dir,
        log_file=log_file,
    )

    # Assert
    assert isinstance(silver_data, pd.DataFrame)
    assert len(silver_data) == 2

    assert silver_data.loc[0, "sales_amount"] == 300.00
    assert silver_data.loc[1, "sales_amount"] == 250.00

    assert output.exists()
    assert log_file.exists()

    saved_data = pd.read_csv(output)

    assert len(saved_data) == 2
    assert "sales_amount" in saved_data.columns



def test_silver_pipeline_rejects_invalid_data(tmp_path):
    # Arrange
    source = tmp_path / "invalid_retail.csv"
    create_source_csv(source)

    dataframe = pd.read_csv(source)

    # Assign a negative integer to the integer column
    dataframe.loc[0, "quantity"] = -5

    dataframe.to_csv(source, index=False)

    output = tmp_path / "silver" / "invalid_silver.csv"

    # Act and Assert
    with pytest.raises(
        ValueError,
        match="Transaction validation failed",
    ):
        run_silver_pipeline(
            source_path=source,
            output_path=output,
            metadata_dir=tmp_path / "metadata",
            log_file=tmp_path / "logs" / "pipeline.log",
        )

    assert not output.exists()

