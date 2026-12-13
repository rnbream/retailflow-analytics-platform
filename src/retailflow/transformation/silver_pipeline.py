import logging
from pathlib import Path

import pandas as pd

from retailflow.ingestion.ingestion_pipeline import (
    run_csv_ingestion,
)
from retailflow.transformation.transaction_transformation import (
    transform_transactions,
)
from retailflow.validation.data_validation import (
    validate_transactions,
)
from retailflow.validation.data_quality_report import (
    create_data_quality_report,
    save_data_quality_report,
)


logger = logging.getLogger(__name__)


def run_silver_pipeline(
    source_path: str | Path,
    output_path: str | Path = (
        "data/silver/retail_transactions_silver.csv"
    ),
    metadata_dir: str | Path = "data/bronze/metadata",
    log_file: str | Path = "logs/retailflow.log",
    quality_report_path: str | Path = (
        "data/quality_reports/"
        "retail_transactions_quality_report.json"
    ),
) -> pd.DataFrame:
    """
    Execute the complete Bronze-to-Silver pipeline.
    """

    logger.info("Starting Bronze-to-Silver pipeline.")

    try:
        # 1. Ingest Bronze data
        bronze_data, _ = run_csv_ingestion(
            source_path=source_path,
            metadata_dir=metadata_dir,
            log_file=log_file,
        )

        # 2. Validate Bronze data
        validation_result = validate_transactions(
            bronze_data
        )

        # 3. Generate and save data quality report
        quality_report = create_data_quality_report(
            validation_result
        )

        save_data_quality_report(
            quality_report,
            quality_report_path,
        )

        logger.info(
            "Data quality report saved | Status: %s | "
            "Errors: %d",
            quality_report.status,
            quality_report.error_count,
        )

        # 4. Reject invalid data after saving the report
        if not validation_result.is_valid:
            error_details = "; ".join(
                validation_result.errors
            )

            raise ValueError(
                f"Transaction validation failed: {error_details}"
            )

        # 5. Transform validated transactions
        silver_data = transform_transactions(
            bronze_data,
            validation_result=validation_result,
        )

        # 6. Prepare Silver output directory
        destination = Path(output_path)
        destination.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        # 7. Persist Silver data
        silver_data.to_csv(
            destination,
            index=False,
        )

        logger.info(
            "Silver pipeline completed successfully | "
            "Rows: %d | Columns: %d | Output: %s",
            len(silver_data),
            len(silver_data.columns),
            destination,
        )

        return silver_data

    except Exception:
        logger.exception(
            "Bronze-to-Silver pipeline failed."
        )
        raise
