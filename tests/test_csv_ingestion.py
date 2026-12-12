import pandas as pd
import pytest

from src.retailflow.ingestion.csv_ingestion import load_csv

# Test case function for successful CSV loading
def test_load_csv_successfully(tmp_path):

    # Arrange: create a sample CSV file
    csv_file = tmp_path / "sample.csv"

    csv_file.write_text(
        "transaction_id,quantity,unit_price\n"
        "TXN-001,2,150.00\n"
        "TXN-002,1,250.00\n",
        encoding="utf-8"
    )

    # Act: load the CSV
    dataframe = load_csv(csv_file)

    # Assert: verify the result
    assert isinstance(dataframe, pd.DataFrame)
    assert len(dataframe) == 2
    assert len(dataframe.columns) == 3
    assert dataframe.iloc[0]["transaction_id"] == "TXN-001"

# Test case function for file not found scenario
def test_load_csv_file_not_found():
    with pytest.raises(FileNotFoundError):
        load_csv("data/bronze/nonexistent.csv")

# Test case function for empty CSV file scenario
def test_load_csv_empty_file(tmp_path):
    
    # Arrange: create an empty CSV file
    csv_file = tmp_path / "empty.csv"
    csv_file.write_text("", encoding="utf-8")

    # Act and Assert
    with pytest.raises(ValueError, match="CSV file is empty"):
        load_csv(csv_file)
