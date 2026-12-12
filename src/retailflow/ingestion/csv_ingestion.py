import logging
from pathlib import Path
import pandas as pd

logger = logging.getLogger(__name__)

# FUNCTION DEFINITION
def load_csv(file_path: str | Path) -> pd.DataFrame:
    """
    Load a CSV file into a Pandas DataFrame.

    Args:
        file_path: Path to the CSV file.

    Returns:
        pd.DataFrame: Loaded CSV records.

    Raises:
        FileNotFoundError: If the specified file does not exist.
        ValueError: If the CSV file is empty.
    """

    # Convert the file path to a Path object for consistency
    path = Path(file_path)

    # Configure logging for this function
    logger.info("Starting CSV ingestion: %s", path)

    # Check if the file exists
    if not path.exists():
        logger.error("CSV file not found: %s", path)
        raise FileNotFoundError(f"CSV file not found: {path}")

    try:
        # Load the CSV file into a DataFrame
        dataframe = pd.read_csv(path)

    # Handle the case where the CSV file is empty
    except pd.errors.EmptyDataError as error:
        logger.error("CSV file is empty: %s", path)

        raise ValueError(
            f"CSV file is empty: {path}"
        ) from error

    # Log the successful ingestion of the CSV file
    logger.info(
        "CSV ingestion successful | File: %s | Rows: %d | Columns: %d",
        path,
        len(dataframe),
        len(dataframe.columns),
    )

    return dataframe
