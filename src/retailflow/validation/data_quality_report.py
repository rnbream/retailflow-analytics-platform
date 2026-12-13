import json
from dataclasses import asdict
from pathlib import Path

from dataclasses import dataclass
from datetime import datetime, timezone
from retailflow.validation.data_validation import ValidationResult


@dataclass
class DataQualityReport:
    total_rows: int
    is_valid: bool
    status: str
    error_count: int
    errors: list[str]
    generated_at: str


def create_data_quality_report(validation_result: ValidationResult) -> DataQualityReport:

    status = "passed" if validation_result.is_valid else "failed"

    report = DataQualityReport(
        total_rows=validation_result.row_count,
        is_valid=validation_result.is_valid,
        status=status,
        error_count=len(validation_result.errors),
        errors=validation_result.errors.copy(),
        generated_at=datetime.now(timezone.utc).isoformat(),
    )

    return report


def save_data_quality_report(report: DataQualityReport, output_path: str | Path) -> None:

    report_path = Path(output_path)
    report_path.parent.mkdir(parents=True, exist_ok=True)

    with report_path.open("w", encoding="utf-8") as file:
        json.dump(asdict(report), file, indent=4)

