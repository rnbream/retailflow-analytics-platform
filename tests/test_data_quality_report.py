import json
from retailflow.validation.data_quality_report import (create_data_quality_report)
from retailflow.validation.data_quality_report import (save_data_quality_report)
from retailflow.validation.data_validation import ValidationResult


def test_create_successful_data_quality_report():
    validation_result = ValidationResult(
        is_valid=True,
        row_count=100,
        errors=[],
    )

    report = create_data_quality_report(validation_result)

    assert report.total_rows == 100
    assert report.is_valid is True
    assert report.status == "passed"
    assert report.error_count == 0
    assert report.errors == []
    assert report.generated_at is not None


def test_create_failed_data_quality_report():
    validation_result = ValidationResult(
        is_valid=False,
        row_count=100,
        errors=[
            "Duplicate transaction IDs detected.",
            "Invalid quantity values detected.",
        ],
    )

    report = create_data_quality_report(validation_result)

    assert report.total_rows == 100
    assert report.is_valid is False
    assert report.status == "failed"
    assert report.error_count == 2
    assert len(report.errors) == 2


def test_report_does_not_modify_validation_errors():
    original_errors = ["Duplicate transaction IDs detected."]

    validation_result = ValidationResult(
        is_valid=False,
        row_count=10,
        errors=original_errors,
    )

    report = create_data_quality_report(validation_result)

    report.errors.append("Additional report error.")

    assert validation_result.errors == original_errors



def test_save_data_quality_report(tmp_path):
    validation_result = ValidationResult(
        is_valid=True,
        row_count=100,
        errors=[],
    )

    report = create_data_quality_report(validation_result)

    output_path = tmp_path / "quality_reports" / "report.json"

    save_data_quality_report(report, output_path)

    assert output_path.exists()

    with output_path.open("r", encoding="utf-8") as file:
        saved_report = json.load(file)

    assert saved_report["total_rows"] == 100
    assert saved_report["status"] == "passed"
    assert saved_report["error_count"] == 0

