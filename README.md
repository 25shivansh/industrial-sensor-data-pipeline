# Industrial Sensor ETL Pipeline

A modular ETL (Extract, Transform, Load) pipeline built using **Python**, **Pandas**, **PostgreSQL**, and **Docker** to process industrial sensor data for predictive maintenance analytics.

The project demonstrates core data engineering concepts including data validation, cleaning, feature engineering, automated database loading, and SQL analytics.

---

## Features

- Extract sensor data from CSV files
- Validate dataset quality
- Clean and standardize raw data
- Engineer meaningful analytical features
- Store processed data in PostgreSQL
- Perform SQL-based analytics using aggregations, CTEs, and window functions
- Dockerized PostgreSQL setup
- Environment variable based configuration

---

## Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | ETL Pipeline |
| Pandas | Data Processing |
| NumPy | Feature Engineering |
| PostgreSQL | Database |
| SQLAlchemy | Database Connection |
| Docker | PostgreSQL Container |
| python-dotenv | Environment Variables |
| Git | Version Control |

---

## Project Structure

```text
industrial-sensor-etl/
│
├── data/
│   ├── raw/
│   │   └── ai4i2020.csv
│   └── processed/
│       └── processed_sensor_data.csv
│
├── sql/
│   └── analytics.sql
│
├── src/
│   ├── extract.py
│   ├── validate.py
│   ├── clean.py
│   ├── feature_engineering.py
│   └── load.py
│
├── docker-compose.yml
├── Dockerfile
├── main.py
├── requirements.txt
└── README.md
```

---

## ETL Workflow

```text
Raw CSV
    │
    ▼
Extract
    │
    ▼
Validate
    │
    ▼
Clean
    │
    ▼
Feature Engineering
    │
    ▼
Save Processed CSV
    │
    ▼
Load into PostgreSQL
```

---

## Data Validation

The pipeline performs the following validation checks before processing:

- Missing values
- Duplicate records
- Invalid machine types
- Negative tool wear
- Non-positive rotational speed

---

## Data Cleaning

The cleaning module performs:

- Duplicate removal
- Missing value removal
- Column name standardization
- Machine type normalization
- Index reset

---

## Feature Engineering

The following features are created:

| Feature | Description |
|----------|-------------|
| temperature_difference | Difference between process and air temperature |
| power_estimate | Torque × Rotational Speed |
| tool_wear_category | Categorizes tool wear into Low, Medium and High |
| failure_category | Human-readable failure type derived from failure indicators |

---

## SQL Analytics

The project includes SQL queries demonstrating:

- Aggregate Functions
- GROUP BY
- HAVING
- ORDER BY
- Common Table Expressions (CTEs)
- CASE Statements
- Window Functions
- RANK()
- ROW_NUMBER()

---

## Running the Project

### Clone the Repository

```bash
git clone <repository-url>
cd industrial-sensor-etl
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Start PostgreSQL

```bash
docker compose up -d
```

### Run the Pipeline

```bash
python main.py
```

---

## Sample Output

```text
Validation completed.
No data quality issues found.
```

Processed data is:

- Saved as `data/processed/processed_sensor_data.csv`
- Loaded into PostgreSQL table `sensor_data`

---

## Future Improvements

- Airflow-based workflow orchestration
- Incremental ETL processing
- Automated data quality reports
- Interactive dashboard using Streamlit
- Cloud deployment (AWS/GCP/Azure)

---

## Dataset

**AI4I 2020 Predictive Maintenance Dataset**

The dataset contains **10,000 industrial machine records** with sensor measurements including:

- Air Temperature
- Process Temperature
- Rotational Speed
- Torque
- Tool Wear
- Machine Failure Indicators

---

## Author

**Shivansh Singh**

B.Tech Computer Science Engineering
