import csv
import io
import json
import os
from pathlib import Path

from dotenv import load_dotenv
import requests

# 1. Load environment variables from .env
load_dotenv()
api_key = os.getenv("API_KEY")

FALLBACK_CSV = """id,name,department,salary,city
1,Arun,Sales,30000,Chennai
2,Priya,HR,45000,Chennai
3,Rahul,IT,60000,Bangalore
4,Divya,IT,75000,Chennai
5,Karthik,Finance,90000,Mumbai
6,Meena,Sales,52000,Bangalore
7,Suresh,IT,68000,Chennai
8,Anitha,HR,48000,Mumbai"""

csv_path = Path("employees.csv")
if csv_path.exists():
    with csv_path.open(mode="r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
else:
    rows = list(csv.DictReader(io.StringIO(FALLBACK_CSV.strip())))

employees = [
    {
        "id": int(r["id"]),
        "name": r["name"],
        "department": r["department"],
        "salary": int(r["salary"]),
        "city": r["city"],
    }
    for r in rows
]

# Write employees.json
with open("employees.json", mode="w", encoding="utf-8") as f:
    json.dump(employees, f, indent=2)

# Filter salary > 50000 and write high_earners.csv
high_earners = [emp for emp in employees if emp["salary"] > 50000]
with open("high_earners.csv", mode="w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "name", "department", "salary", "city"])
    writer.writeheader()
    writer.writerows(high_earners)

print(f"Rows read: {len(employees)} | High earners: {len(high_earners)}")

# 2. Fetch users API with timeout=5 and error handling
base_url = "https://jsonplaceholder.typicode.com"
headers = {"x-api-key": api_key} if api_key else {}

try:
    resp = requests.get(f"{base_url}/users", headers=headers, timeout=5)
    resp.raise_for_status()
    users_raw = resp.json()

    for u in users_raw[:3]:
        print(f"{u.get('id')} - {u.get('name')} - {u.get('email')}")

    # Parse nested JSON fields safely with .get()
    parsed_users = [
        {
            "id": u.get("id"),
            "name": u.get("name"),
            "email": u.get("email"),
            "city": u.get("address", {}).get("city"),
            "company": u.get("company", {}).get("name"),
        }
        for u in users_raw
    ]

    with open("users.json", mode="w", encoding="utf-8") as f:
        json.dump(parsed_users, f, indent=2)

except requests.exceptions.Timeout:
    print("Error: Request timed out")
except requests.exceptions.ConnectionError:
    print("Error: Connection failed")
except requests.exceptions.HTTPError as e:
    print(f"HTTP Error: {e}")

# 3. Handle 404 on /users/9999
try:
    resp_404 = requests.get(f"{base_url}/users/9999", headers=headers, timeout=5)
    if resp_404.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        resp_404.raise_for_status()
except requests.exceptions.Timeout:
    print("Error: /users/9999 timed out")
except requests.exceptions.ConnectionError:
    print("Error: /users/9999 connection failed")