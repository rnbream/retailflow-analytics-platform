import logging
from pathlib import Path

import pandas as pd

from src.retailflow.logging_config import configure_logging
from src.retailflow.ingestion.csv_ingestion import load_csv
from src.retailflow.ingestion.ingestion_metadata import (IngestionMetadata, create_ingestion_metadata, save_metadata)

logger = logging.getLogger(__name__)

def run_csv_ingestion(
    source_path: str | Path,
    metadata_dir: str | Path = "data/bronze/metadata",
    log_file: str | Path = "logs/retailflow.log",
) -> tuple[pd.DataFrame, IngestionMetadata]:
    """
    Execute the complete CSV ingestion workflow.

    Returns:
        A tuple containing the loaded DataFrame
        and its ingestion metadata.
    """

    configure_logging(log_file)

    source = Path(source_path)

    logger.info("Starting ingestion pipeline.")

    try:
        dataframe = load_csv(source)

        metadata = create_ingestion_metadata(
            source,
            dataframe,
        )

        metadata_path = (
            Path(metadata_dir)
            / f"{source.stem}_metadata.json"
        )

        save_metadata(metadata, metadata_path)

        logger.info(
            "Ingestion pipeline completed successfully. "
            "Metadata saved to: %s",
            metadata_path,
        )

        return dataframe, metadata

    except Exception:
        logger.exception(
            "Ingestion pipeline failed for: %s",
            source,
        )
        raise
