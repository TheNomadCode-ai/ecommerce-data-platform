# E-Commerce Data Platform

An end-to-end data engineering project built using Python, PostgreSQL, and PySpark. This project demonstrates data generation, ingestion, data quality validation, Bronze–Silver–Gold data processing, dimensional modeling, and analytical data preparation.

## Project Overview

The goal of this project was to build an e-commerce data platform that processes raw transactional and customer activity data into structured, analytics-ready datasets.

The platform uses a layered data architecture:

- **Bronze:** Ingests and stores raw source data.
- **Silver:** Cleans, validates, transforms, and standardizes data.
- **Gold:** Builds analytical tables and enriched datasets for reporting.

The project includes both a PostgreSQL-based warehouse implementation and a PySpark processing pipeline.

## Architecture

```text
              E-COMMERCE SOURCE DATA
                       |
          Python Data Generation
                       |
        CSV Files and Nested JSON Files
                       |
             +---------+---------+
             |                   |
       PostgreSQL              PySpark
       Warehouse               Pipeline
             |                   |
          Bronze               Bronze
             |                   |
          Silver               Silver
             |                   |
           Gold                 Gold
             |                   |
      Analytics-Ready     Analytics-Ready
         Datasets            DataFrames
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data generation, ingestion, and pipeline development |
| PostgreSQL 19 | Relational database and data warehouse |
| PySpark 4.3 | Distributed data processing and transformations |
| SQL | Data cleaning, transformations, joins, and analytics |
| Pandas | Data inspection and profiling |
| Git & GitHub | Version control and project management |
| Java 17 | PySpark runtime environment |

## Data Sources

The project uses synthetically generated e-commerce datasets:

| Dataset | Records |
|---|---:|
| Customers | 1,000 |
| Products | 200 |
| Orders | 5,000 |
| Order Items | 10,000 |
| Payments | 5,000 |
| Customer Events | 15,000 |

The datasets include both CSV files and nested JSON files.

To simulate real-world data quality problems, the generated data includes missing customer emails, invalid product prices, invalid order statuses, invalid payment amounts, and invalid customer references.

## PostgreSQL Data Warehouse

The PostgreSQL implementation follows a Bronze–Silver–Gold architecture.

### Bronze Layer

- Loads raw CSV and JSON source data.
- Preserves source values for downstream processing.
- Uses PostgreSQL schemas to organize the warehouse layers.

### Silver Layer

- Validates and cleans source records.
- Handles missing and invalid values.
- Converts raw values into appropriate data types.
- Applies business and referential validation rules.
- Standardizes data for analytical use.

### Gold Layer

Builds analytical structures, including:

- Customer dimension
- Product dimension
- Date dimension
- Sales fact table
- Enriched sales view

The Gold layer contains a fact table with 10,000 sales records and an enriched analytical view.

## PySpark Data Processing Pipeline

The project also includes a modular PySpark pipeline.

The PySpark implementation is organized into separate modules:

- `ingestion.py` – Reads CSV and JSON source datasets.
- `bronze.py` – Creates the Bronze DataFrames.
- `silver.py` – Applies cleaning, validation, and transformation logic.
- `gold.py` – Builds analytical DataFrames.
- `pipeline.py` – Coordinates the processing stages.
- `main.py` – Entry point for pipeline execution.

### PySpark Concepts Practiced

- DataFrame transformations and actions
- Explicit schema definitions using `StructType` and `StructField`
- Handling nested JSON structures
- Filtering, casting, and column transformations
- DataFrame joins and aggregations
- Window functions, ranking, and analytical calculations
- Null handling and data cleaning
- Lazy evaluation and execution plans
- Shuffles, partitions, caching, and repartitioning
- Parquet output and partitioned data storage

## Data Quality and Validation

Data quality was treated as an important part of the pipeline rather than an afterthought.

Examples include:

- Identifying missing customer emails.
- Filtering invalid product prices.
- Validating order statuses.
- Checking payment amounts.
- Detecting invalid customer references in event data.
- Separating invalid records for quarantine where applicable.

## Project Structure

```text
ecommerce-data-platform/
│
├── data/
│   ├── customers.csv
│   ├── products.csv
│   ├── orders.csv
│   ├── order_items.csv
│   ├── payments.json
│   └── customer_events.json
│
├── src/
│   ├── generate_data.py
│   ├── introduce_data_issues.py
│   ├── ingest_data.py
│   ├── profile_data.py
│   ├── db_connection.py
│   ├── spark_session.py
│   │
│   └── pyspark_pipeline/
│       ├── ingestion.py
│       ├── bronze.py
│       ├── silver.py
│       ├── gold.py
│       ├── pipeline.py
│       ├── main.py
│       └── playground.py
│
├── sql/
│   └── postgres/
│       └── ecommerce_platform.sql
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Running the Project

### Prerequisites

- Python
- PostgreSQL
- Java 17
- PySpark
- Git

### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd ecommerce-data-platform
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

```bash
# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure database credentials

Create a `.env` file in the project root and configure your PostgreSQL connection variables according to `src/db_connection.py`.

Do not commit database credentials or other secrets.

### 5. Restore the PostgreSQL database

Create an empty PostgreSQL database named `ecommerce_platform`, then restore the SQL export:

```bash
psql -U postgres -d ecommerce_platform -f sql/postgres/ecommerce_platform.sql
```

The SQL export contains the database snapshot, including its schemas, tables, data, and analytical view.

### 6. Run the PySpark pipeline

Run the pipeline entry point from the project root:

```bash
python src/pyspark_pipeline/main.py
```

## AI Assistance and Personal Contribution

ChatGPT was used as a supporting learning and development tool during this project.

AI assistance included:

- Explaining PySpark concepts such as lazy evaluation, shuffles, partitioning, and window functions.
- Helping troubleshoot errors and understand execution behaviour.
- Providing guidance on code structure and repetitive implementation patterns.
- Supporting documentation and technical explanations.

The project was developed iteratively, with implementation decisions, code execution, debugging, and output validation performed as part of the development process.

AI assistance was used as a support tool, not as a substitute for understanding the underlying concepts or validating the implementation.

## Project Objectives and Learning Outcomes

This project provided practical experience with:

- Building a layered data warehouse.
- Working with structured and semi-structured data.
- Designing data cleaning and validation processes.
- Implementing modular PySpark pipelines.
- Understanding distributed data processing concepts.
- Working with relational data models and analytical datasets.
- Managing a Data Engineering project using Git and GitHub.

---

**Project:** E-Commerce Data Platform  
**Focus:** Data Engineering | Data Warehousing | PySpark | PostgreSQL  
