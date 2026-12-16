# Employee Data Analysis (Week 1 - Day 5 Part 2)

## Overview
Exploratory data analysis and visualisation workflow for employee data on branch `feature/data-analysis` (starting from `employees.csv` kick-off and `clean_data.csv` analysis, with charts saved in `reports/figures/`).

## Summary Findings
- **Kick-off dataset (`employees.csv`):** 8 rows and 5 columns (`id`, `name`, `department`, `salary`, `city`), no missing values or duplicate rows, mean salary `58500`, with 5 business questions and a data dictionary in `project/notebooks/eda_kickoff.ipynb`.
- **Analysis & visuals:** Cleaned salary metrics, department/city comparisons, and 5 charts exported to `reports/figures/`.

## Setup & Requirements
Create a virtual environment and install dependencies:
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt