# Data Validation & Accuracy Monitoring System

## Overview

This project simulates a real-world data validation workflow for EV bike operations data. It uses SQL and Python to identify duplicate records, missing values, invalid date formats, incorrect bike ID formats, suspicious distance values, invalid battery usage, and incorrect time sequences.

The main goal of this project is to improve data quality before the data is used for reporting, dashboarding, and operational analysis.

## Problem Statement

Operational datasets often contain errors such as missing values, duplicate records, format inconsistencies, and invalid ranges. If these issues are not identified early, they can affect reporting accuracy, operational insights, and SLA-driven reporting workflows.

This project solves that problem by building a simple validation system that checks raw EV operations data and generates issue-wise reports along with a cleaned dataset.

## Tools Used

- Python
- Pandas
- NumPy
- SQL
- CSV
- Git
- GitHub

## Dataset Description

The dataset contains sample EV bike operations data with the following columns:

- `record_id`
- `bike_id`
- `trip_date`
- `start_time`
- `end_time`
- `distance_km`
- `battery_used_percent`
- `charge_cycles`
- `operator_name`
- `city`
- `status`
- `last_updated`

The raw dataset intentionally includes common data quality issues such as:

- Duplicate records
- Missing critical values
- Invalid date formats
- Invalid battery percentages
- Suspicious distance values
- Incorrect bike ID formatting
- Incorrect trip time sequence

## Project Structure

```bash
data-validation-monitoring-system/
│
├── data/
│   ├── raw_bike_operations.csv
│   └── cleaned_bike_operations.csv
│
├── sql/
│   ├── schema.sql
│   └── validation_checks.sql
│
├── src/
│   └── validate_data.py
│
├── output/
│   ├── duplicate_records.csv
│   ├── missing_values.csv
│   ├── invalid_battery.csv
│   ├── invalid_distance.csv
│   ├── invalid_bike_ids.csv
│   ├── invalid_dates.csv
│   ├── invalid_timestamps.csv
│   └── validation_report.csv
│
├── docs/
├── README.md
├── requirements.txt
└── .gitignore
```

## Validation Checks Performed

This project performs the following data quality checks:

1. Duplicate trip record detection
2. Missing critical values detection
3. Battery usage range validation
4. Distance range validation
5. Bike ID format validation
6. Date format validation
7. Start time and end time sequence validation

## SQL Validation Logic

SQL queries are used to validate the dataset for:

- Duplicate records
- Missing values
- Invalid numeric ranges
- Incorrect bike ID format
- Wrong date format
- Incorrect time sequence

These checks simulate the kind of validation analysts perform before building reports and dashboards.

## Python Validation Workflow

The Python script performs the following tasks:

- Reads the raw CSV file
- Detects duplicate records
- Identifies missing critical values
- Checks invalid battery usage values
- Checks suspicious distance values
- Validates bike ID pattern
- Validates trip date format
- Checks whether end time is earlier than or equal to start time
- Exports issue-wise CSV reports
- Creates a cleaned dataset after standardization and duplicate removal

## How to Run the Project

Clone the repository and run the following commands:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 src/validate_data.py
```

## Output Files Generated

After execution, the project generates the following files:

- `duplicate_records.csv`
- `missing_values.csv`
- `invalid_battery.csv`
- `invalid_distance.csv`
- `invalid_bike_ids.csv`
- `invalid_dates.csv`
- `invalid_timestamps.csv`
- `validation_report.csv`
- `cleaned_bike_operations.csv`

## Sample Validation Summary

The generated `validation_report.csv` contains:

- Duplicate Records: 2
- Missing Critical Values: 1
- Invalid Battery Usage: 1
- Invalid Distance: 1
- Invalid Bike IDs: 1
- Invalid Dates: 1
- Invalid Time Sequence: 1

## Business Impact

This project demonstrates how operational data can be validated before it is used for reporting and dashboarding. It helps improve data accuracy, maintain data integrity, reduce reporting errors, and support SLA-driven reporting workflows.

## Skills Demonstrated

- Data Validation
- Data Cleaning
- SQL Query Writing
- Python Automation
- Pandas Data Analysis
- CSV Reporting
- Operational Data Quality Checks
- Git and GitHub Version Control

## Resume Project Description

Built a Data Validation & Accuracy Monitoring System using SQL and Python to detect duplicate records, missing values, invalid timestamps, incorrect date formats, invalid bike ID formats, and range errors in EV operations data. Generated issue-wise validation reports and a cleaned dataset to improve reporting accuracy and operational data integrity.