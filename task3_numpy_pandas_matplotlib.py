import io
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# ==========================================
# 1. NumPy Operations
# ==========================================
marks = np.array([
    [78, 85, 80],
    [90, 88, 92],
    [65, 70, 68],
    [82, 76, 84],
])
weights = np.array([0.3, 0.4, 0.3])

student_avgs = marks.mean(axis=1)
subject_avgs = marks.mean(axis=0)
grace_marks = marks + 5
weighted_scores = np.dot(marks, weights)

print(f"Marks shape: {marks.shape}")
print("Student averages:", np.round(student_avgs, 2))
print("Subject averages:", np.round(subject_avgs, 2))
print("Grace marks (+5):\n", grace_marks)
print("Weighted scores:", np.round(weighted_scores, 2))

# ==========================================
# 2. Load employees.csv & Create departments.csv
# ==========================================
FALLBACK_EMPLOYEES = """id,name,department,salary,city
1,Arun,Sales,30000,Chennai
2,Priya,HR,45000,Chennai
3,Rahul,IT,60000,Bangalore
4,Divya,IT,75000,Chennai
5,Karthik,Finance,90000,Mumbai
6,Meena,Sales,52000,Bangalore
7,Suresh,IT,68000,Chennai
8,Anitha,HR,48000,Mumbai"""

emp_path = Path("employees.csv")
df_emp = pd.read_csv(emp_path) if emp_path.exists() else pd.read_csv(io.StringIO(FALLBACK_EMPLOYEES.strip()))

print("\n--- info() ---")
df_emp.info()
print("\n--- describe() ---")
print(df_emp.describe(include="all"))
print("\n--- loc / iloc / filter ---")
print("loc row 0 name:", df_emp.loc[0, "name"])
print("iloc first 2 rows:\n", df_emp.iloc[:2])
print("Salary > 60000:\n", df_emp[df_emp["salary"] > 60000])

departments_data = """department,head,budget
Sales,Vikram,400000
HR,Neha,300000
IT,Rohan,900000
Finance,Anil,500000
Operations,Kavya,250000"""
Path("departments.csv").write_text(departments_data.strip(), encoding="utf-8")
df_dept = pd.read_csv("departments.csv")

# ==========================================
# 3. Dirty Data Creation & Cleaning (2 missing salaries, 1 duplicate)
# ==========================================
dirty_df = pd.concat(
    [
        df_emp.copy(),
        pd.DataFrame([
            {"id": 9, "name": "Kiran", "department": "IT", "salary": np.nan, "city": "Hyderabad"},
            {"id": 10, "name": "Pooja", "department": "Sales", "salary": np.nan, "city": "Chennai"},
        ]),
        df_emp.iloc[[0]].copy(),
    ],
    ignore_index=True,
)

cleaned_df = dirty_df.drop_duplicates().copy()
median_salary = cleaned_df["salary"].median()
cleaned_df["salary"] = cleaned_df["salary"].fillna(median_salary)
cleaned_df["id"] = cleaned_df["id"].astype(int)
cleaned_df["salary"] = cleaned_df["salary"].astype(int)

# ==========================================
# 4. GroupBy Aggregations & Merges
# ==========================================
grp = df_emp.groupby("department")["salary"].agg(
    headcount="count",
    avg_salary="mean",
    max_salary="max",
)
print(
    f"\nHeadcount: Sales {grp.loc['Sales', 'headcount']} | "
    f"HR {grp.loc['HR', 'headcount']} | "
    f"IT {grp.loc['IT', 'headcount']} | "
    f"Finance {grp.loc['Finance', 'headcount']}"
)
print("\nGroupBy summary:\n", grp)

inner_merged = pd.merge(df_emp, df_dept, on="department", how="inner")
left_merged = pd.merge(df_emp, df_dept, on="department", how="left")
outer_merged = pd.merge(df_emp, df_dept, on="department", how="outer")

no_emp_depts = outer_merged[outer_merged["name"].isna()]["department"].unique().tolist()
print(f"\nInner rows: {len(inner_merged)} | Left rows: {len(left_merged)} | Outer rows: {len(outer_merged)}")
print("Outer join - department with no employees listed:", no_emp_depts)

# ==========================================
# 5. Four Matplotlib Charts + Insights
# ==========================================
# Chart 1: Bar chart - Average salary by department
plt.figure(figsize=(7, 4))
dept_avg = df_emp.groupby("department")["salary"].mean()
plt.bar(dept_avg.index, dept_avg.values, color="steelblue", label="Avg Salary")
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()
plt.savefig("chart1_bar_dept_salary.png")
plt.close()
print("Insight 1 (Bar): IT and Finance lead average pay while Sales and HR sit lower.")

# Chart 2: Histogram - Salary distribution
plt.figure(figsize=(7, 4))
plt.hist(df_emp["salary"], bins=5, color="seagreen", edgecolor="black", label="Employees")
plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.legend()
plt.tight_layout()
plt.savefig("chart2_hist_salary.png")
plt.close()
print("Insight 2 (Histogram): Most salaries cluster between 45,000 and 75,000 with one high peak at 90,000.")

# Chart 3: Scatter plot - Employee ID vs Salary
plt.figure(figsize=(7, 4))
plt.scatter(df_emp["id"], df_emp["salary"], color="darkorange", label="Employee Salary")
plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()
plt.savefig("chart3_scatter_id_salary.png")
plt.close()
print("Insight 3 (Scatter): Salaries are spread across employee IDs without a strict upward trend.")

# Chart 4: Line chart - Sorted salary progression
plt.figure(figsize=(7, 4))
sorted_salaries = np.sort(df_emp["salary"].values)
plt.plot(range(1, len(sorted_salaries) + 1), sorted_salaries, marker="o", color="purple", label="Sorted Salary")
plt.title("Sorted Salary Progression")
plt.xlabel("Employee Rank")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()
plt.savefig("chart4_line_sorted_salary.png")
plt.close()
print("Insight 4 (Line): Salary rises steadily from 30,000 to 75,000 before jumping to 90,000.")