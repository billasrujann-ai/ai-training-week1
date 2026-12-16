import csv
import io


# 1. Custom Exception
class InvalidSalaryError(Exception):
    """Raised when an employee has a negative salary."""
    pass


# 2. Function with *args and **kwargs
def bonus(salary, rate=0.1, *extras, **options):
    """Calculate salary * rate + extras, capped at options['cap'] if provided."""
    total = salary * rate + sum(extras)
    if "cap" in options and options["cap"] is not None:
        total = min(total, options["cap"])
    return total


# 3. Base Class & Inheritance
class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Employee: {self.name}, Salary: {self.salary}"


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return f"Manager: {self.name}, Salary: {self.salary}, Team Size: {self.team_size}"


# Sample CSV data (employees.csv)
RAW_CSV = """id,name,department,salary,city
1,Arun,Sales,30000,Chennai
2,Priya,HR,45000,Chennai
3,Rahul,IT,60000,Bangalore
4,Divya,IT,75000,Chennai
5,Karthik,Finance,90000,Mumbai
6,Meena,Sales,52000,Bangalore
7,Suresh,IT,68000,Chennai
8,Anitha,HR,48000,Mumbai"""

reader = csv.DictReader(io.StringIO(RAW_CSV.strip()))
employees = [
    {
        "id": int(row["id"]),
        "name": row["name"],
        "department": row["department"],
        "salary": int(row["salary"]),
        "city": row["city"],
    }
    for row in reader
]

# 4. List comprehension, map + lambda, and filter
above_50k = [emp["name"] for emp in employees if emp["salary"] > 50000]
print("Above 50000:", above_50k)

raised_salaries = list(map(lambda emp: (emp["name"], round(emp["salary"] * 1.1, 2)), employees))
print("10% Raise:", raised_salaries)

chennai_employees = [emp["name"] for emp in filter(lambda emp: emp["city"] == "Chennai", employees)]
print("Chennai:", chennai_employees)

# 5. For loop with continue (skip salary 0) and break (stop after first salary > 85000)
loop_sample = [
    {"name": "ZeroGuy", "salary": 0},
    {"name": "Arun", "salary": 30000},
    {"name": "Karthik", "salary": 90000},
    {"name": "AfterBreak", "salary": 70000},
]

processed_in_loop = []
for person in loop_sample:
    if person["salary"] == 0:
        continue
    processed_in_loop.append(person["name"])
    if person["salary"] > 85000:
        break
print("Loop processed until >85000:", processed_in_loop)

# 6. Custom exception handling with try / except / finally
try:
    bad_emp = Employee("TestUser", -500)
except InvalidSalaryError as e:
    print(f"Error: {e}")
finally:
    print("Transaction finished")

# Quick check for bonus(), Employee, and Manager
print("Bonus test:", bonus(50000, 0.1, 2000, 1000, cap=7000))
mgr = Manager("Divya", 75000, 6)
print(mgr.get_details(), "| Annual:", mgr.annual_salary())