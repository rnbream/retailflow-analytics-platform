import json

import pandas as pd
import pytest

from retailflow.transformation.silver_pipeline import (
    run_silver_pipeline,
)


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


def test_silver_pipeline_creates_successful_quality_report(
    tmp_path,
):
    # Arrange
    source = tmp_path / "retail.csv"
    create_source_csv(source)

    output = tmp_path / "silver" / "retail_silver.csv"
    quality_report_path = (
        tmp_path / "quality_reports" / "quality_report.json"
    )

    # Act
    silver_data = run_silver_pipeline(
        source_path=source,
        output_path=output,
        metadata_dir=tmp_path / "metadata",
        log_file=tmp_path / "logs" / "pipeline.log",
        quality_report_path=quality_report_path,
    )

    # Assert Silver output
    assert isinstance(silver_data, pd.DataFrame)
    assert len(silver_data) == 2
    assert silver_data.loc[0, "sales_amount"] == 300.00
    assert silver_data.loc[1, "sales_amount"] == 250.00
    assert output.exists()

    # Assert quality report
    assert quality_report_path.exists()

    with quality_report_path.open(
        "r",
        encoding="utf-8",
    ) as file:
        report = json.load(file)

    assert report["total_rows"] == 2
    assert report["is_valid"] is True
    assert report["status"] == "passed"
    assert report["error_count"] == 0
    assert report["errors"] == []


def test_silver_pipeline_creates_failed_quality_report(
    tmp_path,
):
    # Arrange
    source = tmp_path / "invalid_retail.csv"
    create_source_csv(source)

    dataframe = pd.read_csv(source)
    dataframe.loc[0, "quantity"] = -5
    dataframe.to_csv(source, index=False)

    output = tmp_path / "silver" / "invalid_silver.csv"
    quality_report_path = (
        tmp_path / "quality_reports" / "failed_report.json"
    )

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
            quality_report_path=quality_report_path,
        )

    # Assert failed quality report was saved
    assert quality_report_path.exists()

    with quality_report_path.open(
        "r",
        encoding="utf-8",
    ) as file:
        report = json.load(file)

    assert report["total_rows"] == 2
    assert report["is_valid"] is False
    assert report["status"] == "failed"
    assert report["error_count"] > 0
    assert len(report["errors"]) > 0

    # Assert invalid data was not written to Silver
    assert not output.exists()