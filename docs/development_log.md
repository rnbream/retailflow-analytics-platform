# RetailFlow Development Log

This log records implemented milestones and the next planned work.
Update it as features are completed and verified.

## Project baseline

**Project:** RetailFlow Analytics Platform\
**Repository:**
https://github.com/rnbream/retailflow-analytics-platform\
**Primary language:** Python\
**Architecture direction:** Bronze → Silver → Gold

The project is being built incrementally, with tests and documentation
maintained alongside implementation.

## Completed milestones

### 1. Python project foundation

-   Established a `src`-layout Python package named `retailflow`.
-   Added `pyproject.toml` with build configuration, project metadata,
    dependencies, and pytest configuration.
-   Added `requirements.txt` for editable installation with database and
    development extras.
-   Established the initial project directory structure.

### 2. Logging and CSV ingestion

-   Added shared logging configuration.
-   Implemented CSV loading with Pandas.
-   Added source-file existence handling.
-   Added handling for empty CSV input.
-   Configured logging to console and `logs/retailflow.log`.

### 3. Ingestion metadata and orchestration

-   Added an `IngestionMetadata` dataclass.
-   Captured source filename, UTC ingestion timestamp, row count, column
    count, and status.
-   Added JSON metadata persistence.
-   Implemented an ingestion pipeline that loads the CSV, creates
    metadata, and saves the metadata file.

### 4. Transaction validation

-   Added validation for required transaction columns.
-   Added missing-value checks.
-   Added duplicate transaction ID detection.
-   Added numeric and positive-value checks for quantity and unit price.
-   Added transaction date parsing checks using the expected timestamp
    format.
-   Added automated validation tests.

### 5. Silver transaction transformation

-   Added text whitespace trimming.
-   Added validation before transformation.
-   Converted transaction date and numeric fields to Silver data types.
-   Added the derived `sales_amount` field.
-   Preserved the original input DataFrame by transforming a copy.
-   Added automated transformation tests.

### 6. Bronze-to-Silver pipeline

-   Added a Silver pipeline orchestrator that invokes Bronze ingestion.
-   Added transformation and Silver CSV persistence.
-   Added output-directory creation and pipeline logging.
-   Added tests for successful output and invalid-input rejection.
-   Added `scripts/run_retailflow_pipeline.py` as the current
    command-line entry point.
-   Resolved package import paths to use `retailflow...` rather than
    `src.retailflow...`.

## Current verification

The project owner reported that the Bronze-to-Silver pipeline and its
tests were successfully verified.

The test suite has been reported as passing with **20 tests** across
ingestion, metadata, validation, transformation, and pipeline behavior.
Re-run the suite before a new release or milestone:

``` powershell
python -m pytest -v
```

## Next milestone

### 7. Silver data quality reporting --- planned

Potential scope: - produce a structured data quality summary; - record
row counts and validation outcomes; - define how rejected records and
validation errors should be reported; - add tests for the reporting
behavior; - document the quality metrics and output format.

The implementation details and output schema should be agreed during
this milestone before they are treated as part of the platform.

## Future milestones

1.  PostgreSQL connectivity and warehouse schema.
2.  Dimensional modeling and SQL transformations.
3.  Gold-layer analytical marts.
4.  Retail sales and product analytics.
5.  Forecasting workflows and evaluation.
6.  Streamlit and Plotly dashboard.
7.  Containerization and workflow orchestration.

## Development conventions

-   Python imports use `retailflow...`; `src` is not part of the import
    path.
-   Follow `snake_case` for Python modules, functions, variables, and
    database fields.
-   Use descriptive tests and add tests with new behavior.
-   Keep `.venv/`, caches, and generated logs out of version control.
-   Update this log and relevant architecture/data documentation when
    behavior changes.
-   Use focused Conventional Commit messages for meaningful milestones.

## Maintenance note

This log summarizes the progress reported during development. Before
publishing a milestone, confirm the actual repository state, rerun
tests, and update any details that have changed.
