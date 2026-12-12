# RetailFlow Analytics Platform

An end-to-end retail data engineering and analytics portfolio project
focused on building a reliable pipeline for retail transaction data,
from raw ingestion to analytics-ready datasets and business
intelligence.

> **Project status:** Bronze ingestion and Silver transformation are
> implemented. Data quality reporting, warehouse modeling, Gold-layer
> marts, and the interactive dashboard are planned or in progress.

## Project objectives

-   Build a modular, testable retail data pipeline.
-   Apply a medallion-style data architecture: Bronze, Silver, and Gold.
-   Validate transaction data before it is promoted to analytics-ready
    layers.
-   Track ingestion activity with logs and metadata.
-   Prepare a foundation for retail sales analytics and forecasting.
-   Demonstrate practical data engineering practices through tests,
    documentation, and version control.

## Current implementation

### Implemented

-   CSV transaction ingestion using Pandas.
-   File-existence and empty-file handling.
-   Application logging to the console and `logs/retailflow.log`.
-   JSON ingestion metadata containing source file, ingestion timestamp,
    row count, column count, and status.
-   Transaction validation for required columns, missing values,
    duplicate transaction IDs, positive numeric quantity and unit price,
    and valid transaction dates.
-   Silver transformation:
    -   trims whitespace from text fields;
    -   validates transaction records;
    -   converts transaction dates and numeric columns to appropriate
        types;
    -   calculates `sales_amount`;
    -   preserves the original input DataFrame.
-   Bronze-to-Silver pipeline orchestration.
-   Automated tests with pytest.

### Planned / upcoming

-   Silver data quality reporting and rejected-record handling.
-   PostgreSQL warehouse integration.
-   Dimensional modeling and SQL transformations.
-   Gold-layer analytical marts.
-   Sales, product, store, and payment analytics.
-   Interactive Streamlit and Plotly dashboard.
-   Forecasting workflows and evaluation metrics.
-   Containerization and orchestration after the core pipeline is
    established.

## Architecture

The target architecture follows a medallion-style flow:

``` text
Source CSV
   |
   v
Bronze layer
Raw transaction data + ingestion metadata
   |
   v
Validation and transformation
   |
   v
Silver layer
Cleaned, typed, validated transactions + sales_amount
   |
   v
Gold layer (planned)
Business-ready analytical marts
   |
   v
Dashboard and analytics (planned)
```

Bronze retains the source data as received. Silver contains cleaned and
validated records with standardized data types and a derived sales
amount. Gold will contain curated datasets designed for business
analysis.

See [`docs/architecture.md`](docs/architecture.md) for more detail.

## Technology stack

  Technology             Intended use
  ---------------------- -----------------------------------------------------
  Python                 Pipeline implementation
  Pandas                 CSV ingestion and tabular transformation
  NumPy                  Numerical operations in future analytical workflows
  pytest                 Automated testing
  PostgreSQL             Planned analytical warehouse
  SQLAlchemy / psycopg   Planned database connectivity
  Streamlit              Planned interactive application
  Plotly                 Planned interactive visualizations
  Git / GitHub           Version control and project collaboration

## Project structure

``` text
retailflow-analytics-platform/
├── app/
│   ├── components/
│   └── pages/
├── config/
├── data/
│   ├── bronze/
│   │   └── metadata/
│   ├── silver/
│   └── gold/
├── docs/
│   ├── architecture.md
│   ├── data_dictionary.md
│   └── development_log.md
├── logs/
├── notebooks/
├── scripts/
│   └── run_retailflow_pipeline.py
├── sql/
│   ├── marts/
│   ├── schemas/
│   ├── staging/
│   └── warehouse/
├── src/
│   └── retailflow/
│       ├── analytics/
│       ├── forecasting/
│       ├── ingestion/
│       ├── transformation/
│       ├── validation/
│       └── logging_config.py
├── tests/
├── pyproject.toml
└── requirements.txt
```

Some directories are placeholders for upcoming project phases. The
structure may evolve as new components are implemented.

## Getting started

### 1. Clone the repository

``` bash
git clone https://github.com/rnbream/retailflow-analytics-platform.git
cd retailflow-analytics-platform
```

### 2. Create and activate a virtual environment

Windows PowerShell:

``` powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

``` powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

The project uses an editable install through `requirements.txt`, so the
`retailflow` package can be imported from the `src` directory.

## Run the pipeline

With the virtual environment activated and the sample Bronze CSV
available:

``` powershell
python scripts/run_retailflow_pipeline.py
```

The current pipeline reads the Bronze transaction CSV, creates ingestion
metadata, validates and transforms the records, and writes the Silver
CSV output.

Default paths used by the Silver pipeline:

-   Source: `data/bronze/retail_transactions.csv`
-   Silver output: `data/silver/retail_transactions_silver.csv`
-   Ingestion metadata: `data/bronze/metadata/`
-   Log file: `logs/retailflow.log`

## Run tests

From the project root:

``` powershell
python -m pytest -v
```

Tests cover CSV ingestion, ingestion metadata, ingestion orchestration,
transaction validation, transaction transformation, and the Silver
pipeline.

## Data dictionary

The current transaction source contains these fields:

  -----------------------------------------------------------------------
  Column                              Description
  ----------------------------------- -----------------------------------
  `transaction_id`                    Unique identifier for a transaction

  `transaction_date`                  Transaction date and time; expected
                                      format is `YYYY-MM-DD HH:MM:SS`

  `customer_id`                       Identifier of the customer
                                      associated with the transaction

  `product_id`                        Identifier of the product sold

  `quantity`                          Number of units in the transaction;
                                      must be greater than zero

  `unit_price`                        Price per unit; must be greater
                                      than zero

  `store_id`                          Identifier of the store where the
                                      transaction occurred

  `payment_method`                    Payment method recorded for the
                                      transaction

  `sales_amount`                      Derived in Silver as
                                      `quantity * unit_price`, rounded to
                                      two decimal places
  -----------------------------------------------------------------------

See [`docs/data_dictionary.md`](docs/data_dictionary.md) for definitions
and validation rules.

## Development status

The project is being developed incrementally. The current focus is
strengthening the Silver layer with data quality reporting before moving
into warehouse integration and Gold-layer analytics.

See [`docs/development_log.md`](docs/development_log.md) for milestone
notes.

## Notes

-   The sample retail transaction dataset is synthetic and intended for
    development and demonstration.
-   Do not commit `.venv/`, cache files, generated logs, or other local
    environment artifacts.
-   Keep documentation aligned with the actual implementation. Features
    marked as planned should not be represented as completed.
