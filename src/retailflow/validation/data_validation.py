from dataclasses import dataclass, field
import pandas as pd

REQUIRED_COLUMNS = [
    "transaction_id",
    "transaction_date",
    "customer_id",
    "product_id",
    "quantity",
    "unit_price",
    "store_id",
    "payment_method",
]


@dataclass
class ValidationResult:
    is_valid: bool
    row_count: int
    errors: list[str] = field(default_factory=list)


def validate_transactions(
    dataframe: pd.DataFrame,
) -> ValidationResult:
    """
    Validate retail transaction records.

    Returns a ValidationResult containing
    validation status and detected errors.
    """

    errors = []

    # 1. Check required columns
    missing_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column not in dataframe.columns
    ]

    if missing_columns:
        errors.append(
            f"Missing required columns: {missing_columns}"
        )

        return ValidationResult(
            is_valid=False,
            row_count=len(dataframe),
            errors=errors,
        )

    # 2. Check missing values
    for column in REQUIRED_COLUMNS:
        if dataframe[column].isna().any():
            errors.append(
                f"Column '{column}' contains missing values."
            )

    # 3. Check duplicate transaction IDs
    if dataframe["transaction_id"].duplicated().any():
        errors.append(
            "Duplicate transaction IDs detected."
        )

    # 4. Validate quantity
    quantity = pd.to_numeric(
        dataframe["quantity"],
        errors="coerce",
    )

    if quantity.isna().any() or (quantity <= 0).any():
        errors.append(
            "Quantity must contain valid positive numbers."
        )

    # 5. Validate unit price
    unit_price = pd.to_numeric(
        dataframe["unit_price"],
        errors="coerce",
    )

    if unit_price.isna().any() or (unit_price <= 0).any():
        errors.append(
            "Unit price must contain valid positive numbers."
        )

    # 6. Validate transaction dates
    transaction_dates = pd.to_datetime(
        dataframe["transaction_date"],
        format="%Y-%m-%d %H:%M:%S",
        errors="coerce",
    )

    if transaction_dates.isna().any():
        errors.append(
            "Invalid transaction dates detected."
        )

    return ValidationResult(
        is_valid=len(errors) == 0,
        row_count=len(dataframe),
        errors=errors,
    )
