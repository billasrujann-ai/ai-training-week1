import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("employees.csv")

# 1. Bar chart: average salary per department with values on bars
dept_avg = df.groupby("department")["salary"].mean()

plt.figure(figsize=(6, 4))
bars = plt.bar(dept_avg.index, dept_avg.values)
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

for b in bars:
    val = b.get_height()
    plt.text(b.get_x() + b.get_width() / 2, val, f"{val:.0f}", ha="center", va="bottom")

plt.tight_layout()
plt.savefig("dept_avg.png")
plt.close()

# 2. Histogram: salaries with 5 bins
plt.figure(figsize=(6, 4))
plt.hist(df["salary"], bins=5, edgecolor="black")
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Employees")
plt.tight_layout()
plt.savefig("salary_hist.png")
plt.close()

# 3. Scatter plot: id vs salary coloured by department with legend
plt.figure(figsize=(6, 4))
for dept, part in df.groupby("department"):
    plt.scatter(part["id"], part["salary"], label=dept)

plt.title("ID vs Salary by Department")
plt.xlabel("ID")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()
plt.savefig("id_vs_salary.png")
plt.close()

# 4. Line chart: monthly sales (Jan to Jun) with markers
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

plt.figure(figsize=(6, 4))
plt.plot(months, sales, marker="o")
plt.title("Monthly Sales (Jan - Jun)")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("monthly_sales.png")
plt.close()

# Bonus: 2x2 grid with all 4 charts
fig, ax = plt.subplots(2, 2, figsize=(10, 7))

b2 = ax[0, 0].bar(dept_avg.index, dept_avg.values)
ax[0, 0].set_title("Avg Salary / Dept")
ax[0, 0].set_xlabel("Department")
ax[0, 0].set_ylabel("Salary")
for b in b2:
    val = b.get_height()
    ax[0, 0].text(b.get_x() + b.get_width() / 2, val, f"{val:.0f}", ha="center", va="bottom", fontsize=8)

ax[0, 1].hist(df["salary"], bins=5, edgecolor="black")
ax[0, 1].set_title("Salary Histogram")
ax[0, 1].set_xlabel("Salary")
ax[0, 1].set_ylabel("Count")

for dept, part in df.groupby("department"):
    ax[1, 0].scatter(part["id"], part["salary"], label=dept)
ax[1, 0].set_title("ID vs Salary")
ax[1, 0].set_xlabel("ID")
ax[1, 0].set_ylabel("Salary")
ax[1, 0].legend(fontsize=8)

ax[1, 1].plot(months, sales, marker="o")
ax[1, 1].set_title("Monthly Sales")
ax[1, 1].set_xlabel("Month")
ax[1, 1].set_ylabel("Sales")

plt.tight_layout()
plt.savefig("all_4_charts.png")
plt.close()

print("Charts saved successfully!")