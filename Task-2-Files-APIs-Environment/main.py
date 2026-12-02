import csv
import json
import os
import requests
from pathlib import Path
from dotenv import load_dotenv

# Folder setup
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_DIR.mkdir(exist_ok=True)

# Load environment variable
load_dotenv(BASE_DIR / ".env")
API_KEY = os.getenv("API_KEY")

print("Task 2 started successfully")
print("API Key loaded:", API_KEY is not None)

# Read employees CSV
employees = []

with open(DATA_DIR / "employees.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["id"] = int(row["id"])
        row["salary"] = int(row["salary"])
        employees.append(row)

print("Rows read:", len(employees))

# Save employees as JSON
with open(OUTPUT_DIR / "employees.json", "w") as file:
    json.dump(employees, file, indent=4)

print("employees.json created successfully")

# Find high earners
high_earners = []

for employee in employees:
    if employee["salary"] > 50000:
        high_earners.append(employee)

print("High earners:", len(high_earners))

# Save high earners as CSV
if employees:
    with open(OUTPUT_DIR / "high_earners.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=employees[0].keys()
        )
        writer.writeheader()
        writer.writerows(high_earners)

print("high_earners.csv created successfully")

# API request
try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users",
        timeout=5
    )

    response.raise_for_status()
    users = response.json()

    print("First 3 users:")

    for user in users[:3]:
        print(
            user.get("id"),
            "-",
            user.get("name"),
            "-",
            user.get("email")
        )

    # Parse nested JSON
    user_details = []

    for user in users:
        address = user.get("address", {})
        company = user.get("company", {})

        user_details.append({
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "city": address.get("city"),
            "company": company.get("name")
        })

    with open(OUTPUT_DIR / "users.json", "w") as file:
        json.dump(user_details, file, indent=4)

    print("users.json created successfully")

except requests.exceptions.Timeout:
    print("API request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error")

except requests.exceptions.RequestException as error:
    print("API error:", error)

# Check 404 error
try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/9999",
        timeout=5
    )

    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        print("Status code:", response.status_code)

except requests.exceptions.RequestException as error:
    print("API error:", error)