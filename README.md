# Employee Data Analysis (Week 1 - Day 5 Part 2)

## Overview
Exploratory data analysis and visualisation workflow for employee data on branch `feature/data-analysis`.

## Summary Findings
- **Kick-off dataset (`employees.csv`):** 8 rows and 5 columns (`id`, `name`, `department`, `salary`, `city`), no missing values or duplicate rows, mean salary `58500`.
- **Analysis & visuals:** Cleaned salary metrics, department/city comparisons, and 5 charts saved in `reports/figures/`.

## Setup & Requirements
Create a virtual environment and install dependencies:
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

## How to Run
1. Open the project folder in VS Code and select your Python environment.
2. Run the notebook cells in `project/notebooks/eda_kickoff.ipynb` and `project/notebooks/day5_data_cleaning.ipynb` to generate charts in `reports/figures/`.
3. Export the notebook as an HTML report:
jupyter nbconvert --to html project/notebooks/day5_data_cleaning.ipynb --output ../reports/report.html
4. Commit and push changes to `feature/data-analysis`, open a Pull Request to `main`, get review, and merge.