import logging
from pathlib import Path

# FUNCTION DEFINITION
def configure_logging(
    log_file: str | Path = "logs/retailflow.log"
) -> None:
    """
    Configure application logging.

    Logs are written to both the terminal and a log file.
    """

    # Create log directory if it doesn't exist
    log_path = Path(log_file)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    # Configure logging settings
    logging.basicConfig(
        level=logging.INFO,
        format=(
            "%(asctime)s | %(levelname)s | "
            "%(name)s | %(message)s"
        ),
        handlers=[
            logging.FileHandler(log_path, encoding="utf-8"),
            logging.StreamHandler(),
        ],
        force=True,
    )
