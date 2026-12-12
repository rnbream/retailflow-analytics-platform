# RetailFlow Architecture

## 1. Purpose

RetailFlow is designed as an end-to-end retail data engineering and
analytics platform. Its target flow moves retail transaction data from
source files into clean, validated datasets and, in later phases,
curated analytical marts and business intelligence outputs.

The architecture uses a medallion-style organization: Bronze, Silver,
and Gold.

## 2. High-level data flow

``` text
Retail transaction CSV
        |
        v
+----------------------+
| Bronze                |
| Raw source data       |
| Ingestion metadata    |
+----------------------+
        |
        v
+----------------------+
| Validation            |
| Required fields       |
| Nulls and duplicates  |
| Numeric/date checks   |
+----------------------+
        |
        v
+----------------------+
| Silver                |
| Cleaned and typed     |
| Validated transactions|
| Derived sales_amount  |
+----------------------+
        |
        v
+----------------------+
| Gold (planned)        |
| Business-ready marts  |
+----------------------+
        |
        v
+----------------------+
| BI and analytics      |
| Streamlit / Plotly    |
| Planned               |
+----------------------+
```

## 3. Layers

### Bronze --- raw ingestion

**Purpose:** Preserve the source data in its received form and record
basic ingestion information.

**Current implementation:** - Reads a CSV file with Pandas. - Checks
whether the source file exists. - Handles empty CSV files as an input
error. - Writes JSON ingestion metadata. - Logs pipeline activity to the
console and a log file.

**Current paths:** - Source dataset:
`data/bronze/retail_transactions.csv` - Metadata directory:
`data/bronze/metadata/` - Log file: `logs/retailflow.log`

The ingestion metadata records the source filename, UTC ingestion
timestamp, row count, column count, and status.

### Validation

**Purpose:** Prevent invalid transaction records from entering the
Silver layer.

Current checks include: - all required transaction columns are
present; - required fields do not contain missing values; - transaction
IDs are unique; - quantity is numeric and greater than zero; - unit
price is numeric and greater than zero; - transaction date matches the
expected timestamp format and can be parsed.

The current validation function returns a validation result with
validity status, row count, and a list of errors. The current pipeline
rejects invalid input rather than writing an invalid Silver output.

### Silver --- cleaned and standardized data

**Purpose:** Produce a consistent, analytics-ready transaction dataset.

**Current implementation:** - trims leading and trailing whitespace from
text columns; - validates the cleaned input; - converts
`transaction_date` to a datetime type; - converts `quantity` to
`int64`; - converts `unit_price` to `float64`; - calculates
`sales_amount` as quantity multiplied by unit price, rounded to two
decimal places; - works on a copy of the input DataFrame rather than
mutating the caller's DataFrame; - writes the transformed dataset as
CSV.

**Current output:** `data/silver/retail_transactions_silver.csv`

### Gold --- curated analytics (planned)

Gold is intended to contain business-ready datasets for reporting and
analysis. Candidate marts may include sales performance, product
performance, store performance, and payment mix. Exact schemas and
business definitions will be documented when this layer is designed and
implemented.

### Serving and visualization (planned)

Streamlit and Plotly are included in the project's dependency setup for
a future interactive analytics application. Dashboard pages and metrics
will be implemented after the underlying analytical datasets are stable.

## 4. Python package organization

The application code lives under `src/retailflow/`.

  -----------------------------------------------------------------------
  Package/module                      Responsibility
  ----------------------------------- -----------------------------------
  `ingestion/`                        CSV loading, ingestion metadata,
                                      and ingestion orchestration

  `validation/`                       Transaction data validation

  `transformation/`                   Silver transformation and pipeline
                                      orchestration

  `logging_config.py`                 Shared logging configuration

  `analytics/`                        Reserved for future analytical
                                      logic

  `forecasting/`                      Reserved for future forecasting
                                      logic
  -----------------------------------------------------------------------

The `src` directory is the source root, not part of the Python import
namespace. Imports should use `retailflow...`, for example:

``` python
from retailflow.transformation.silver_pipeline import run_silver_pipeline
```

## 5. Execution

The current project entry point is:

``` powershell
python scripts/run_retailflow_pipeline.py
```

The runner invokes the Silver pipeline. The Silver pipeline calls the
Bronze ingestion workflow, transforms the transactions, and writes the
Silver output.

## 6. Reliability and testing

The project uses pytest for automated tests. Tests currently cover: -
successful CSV loading; - missing and empty source files; - ingestion
metadata creation and persistence; - ingestion pipeline behavior; -
transaction validation rules; - Silver transformation behavior; - Silver
pipeline success and invalid-input handling.

The intended engineering practice is to add or update tests alongside
each new pipeline feature.

## 7. Planned architecture extensions

1.  Add Silver data quality reporting and clearer audit outputs.
2.  Define warehouse schemas and connect to PostgreSQL.
3.  Design dimensional models and SQL transformations.
4.  Build Gold-layer marts with documented business logic.
5.  Add analytical and forecasting workflows.
6.  Build Streamlit pages and Plotly visualizations.
7.  Introduce containerization and orchestration once the pipeline
    components are stable.
