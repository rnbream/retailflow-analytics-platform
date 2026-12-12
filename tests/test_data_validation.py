import pandas as pd

from src.retailflow.validation.data_validation import (validate_transactions)

def create_valid_dataframe():
    return pd.DataFrame({
        "transaction_id": ["TXN-001", "TXN-002"],
        "transaction_date": [
            "2026-12-01 08:15:00",
            "2026-12-01 09:30:00",
        ],
        "customer_id": ["CUST-001", "CUST-002"],
        "product_id": ["PROD-001", "PROD-002"],
        "quantity": [2, 1],
        "unit_price": [150.00, 250.00],
        "store_id": ["STORE-001", "STORE-002"],
        "payment_method": ["Cash", "Card"],
    })


def test_valid_transactions():
    dataframe = create_valid_dataframe()

    result = validate_transactions(dataframe)

    assert result.is_valid is True
    assert result.row_count == 2
    assert result.errors == []


def test_duplicate_transaction_ids():
    dataframe = create_valid_dataframe()
    dataframe.loc[1, "transaction_id"] = "TXN-001"

    result = validate_transactions(dataframe)

    assert result.is_valid is False
    assert any(
        "Duplicate transaction IDs" in error
        for error in result.errors
    )


def test_invalid_quantity():
    dataframe = create_valid_dataframe()
    dataframe.loc[0, "quantity"] = -2

    result = validate_transactions(dataframe)

    assert result.is_valid is False
    assert any(
        "Quantity must" in error
        for error in result.errors
    )


def test_missing_required_column():
    dataframe = create_valid_dataframe()
    dataframe = dataframe.drop(columns=["customer_id"])

    result = validate_transactions(dataframe)

    assert result.is_valid is False
    assert any(
        "Missing required columns" in error
        for error in result.errors
    )


def test_invalid_transaction_date():
    dataframe = create_valid_dataframe()
    dataframe.loc[0, "transaction_date"] = "not-a-date"

    result = validate_transactions(dataframe)

    assert result.is_valid is False
    assert any(
        "Invalid transaction dates" in error
        for error in result.errors
    )


def test_invalid_date_format():
    dataframe = create_valid_dataframe()

    dataframe.loc[0, "transaction_date"] = "12/01/2026"

    result = validate_transactions(dataframe)

    assert result.is_valid is False
    assert any(
        "Invalid transaction dates" in error
        for error in result.errors
    )
