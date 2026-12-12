import pandas as pd
import pytest
from src.retailflow.transformation.transaction_transformation import (transform_transactions)


def create_valid_dataframe():
    return pd.DataFrame({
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


def test_transform_transactions_successfully():
    dataframe = create_valid_dataframe()

    transformed = transform_transactions(dataframe)

    assert len(transformed) == 2
    assert "sales_amount" in transformed.columns

    assert transformed.loc[0, "sales_amount"] == 300.00
    assert transformed.loc[1, "sales_amount"] == 250.00


def test_transaction_date_converted_to_datetime():
    dataframe = create_valid_dataframe()

    transformed = transform_transactions(dataframe)

    assert pd.api.types.is_datetime64_any_dtype(
        transformed["transaction_date"]
    )


def test_numeric_columns_converted_correctly():
    dataframe = create_valid_dataframe()

    transformed = transform_transactions(dataframe)

    assert pd.api.types.is_integer_dtype(
        transformed["quantity"]
    )

    assert pd.api.types.is_float_dtype(
        transformed["unit_price"]
    )


def test_original_dataframe_is_not_modified():
    dataframe = create_valid_dataframe()
    original = dataframe.copy(deep=True)

    transform_transactions(dataframe)

    pd.testing.assert_frame_equal(dataframe, original)


def test_invalid_data_is_rejected():
    dataframe = create_valid_dataframe()

    dataframe.loc[0, "quantity"] = "-5"

    with pytest.raises(
        ValueError,
        match="Transaction validation failed",
    ):
        transform_transactions(dataframe)


def test_text_values_are_trimmed():
    dataframe = create_valid_dataframe()

    dataframe.loc[0, "transaction_id"] = " TXN-001 "

    transformed = transform_transactions(dataframe)

    assert transformed.loc[0, "transaction_id"] == "TXN-001"
