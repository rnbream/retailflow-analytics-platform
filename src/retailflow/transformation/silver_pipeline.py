import logging
from pathlib import Path
import pandas as pd
from retailflow.ingestion.ingestion_pipeline import (run_csv_ingestion)
from retailflow.transformation.transaction_transformation import (transform_transactions)


logger = logging.getLogger(__name__)


def run_silver_pipeline(
    source_path: str | Path,
    output_path: str | Path = (
        "data/silver/retail_transactions_silver.csv"
    ),
    metadata_dir: str | Path = "data/bronze/metadata",
    log_file: str | Path = "logs/retailflow.log",
) -> pd.DataFrame:
    """
    Execute the complete Bronze-to-Silver pipeline.

    Returns:
        pd.DataFrame: Transformed Silver records.
    """

    logger.info("Starting Bronze-to-Silver pipeline.")

    try:
        # 1. Ingest Bronze data
        bronze_data, _ = run_csv_ingestion(
            source_path=source_path,
            metadata_dir=metadata_dir,
            log_file=log_file,
        )

        # 2. Validate and transform transactions
        silver_data = transform_transactions(bronze_data)

        # 3. Prepare output directory
        destination = Path(output_path)
        destination.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        # 4. Persist Silver data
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
        logger.exception("Bronze-to-Silver pipeline failed.")
        raise
