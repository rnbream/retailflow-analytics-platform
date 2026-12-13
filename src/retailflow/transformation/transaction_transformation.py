import pandas as pd
from retailflow.validation.data_validation import (validate_transactions)
from retailflow.validation.data_validation import (ValidationResult, validate_transactions)

def transform_transactions(
    dataframe: pd.DataFrame,
    validation_result: ValidationResult | None = None
) -> pd.DataFrame:
    transformed = dataframe.copy()

    text_columns = transformed.select_dtypes(
        include=["object", "string"]
    ).columns

    for column in text_columns:
        transformed[column] = transformed[column].str.strip()

    if validation_result is None:
        validation_result = validate_transactions(transformed)

    if not validation_result.is_valid:
        error_details = "; ".join(validation_result.errors)
        raise ValueError(
            f"Transaction validation failed: {error_details}"
        )

    # 4. Standardize data types
    transformed["transaction_date"] = pd.to_datetime(
        transformed["transaction_date"],
        format="%Y-%m-%d %H:%M:%S",
    )

    transformed["quantity"] = pd.to_numeric(
        transformed["quantity"]
    ).astype("int64")

    transformed["unit_price"] = pd.to_numeric(
        transformed["unit_price"]
    ).astype("float64")

    # 5. Calculate sales amount
    transformed["sales_amount"] = (
        transformed["quantity"] * transformed["unit_price"]
    ).round(2)

    return transformed
