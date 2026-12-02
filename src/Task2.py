import csv
import json
import os
import requests

from pathlib import Path
from dotenv import load_dotenv

# Project root and data folder
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

# Load environment variables
load_dotenv(ROOT / ".env")

api_key = os.getenv("API_KEY")

if api_key:
    print("API key loaded successfully")
else:
    print("API key not found")


# Read employees.csv
with open(DATA / "employees.csv", "r", encoding="utf-8") as file:
    employees = list(csv.DictReader(file))

# Convert numeric fields
for emp in employees:
    emp["id"] = int(emp["id"])
    emp["salary"] = int(emp["salary"])

# Write employees.json
with open(DATA / "employees.json", "w", encoding="utf-8") as file:
    json.dump(employees, file, indent=4)

# Filter high earners
high_earners = [
    emp for emp in employees
    if emp["salary"] > 50000
]

# Write high_earners.csv
with open(DATA / "high_earners.csv", "w",
          newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=["id", "name", "department", "salary", "city"]
    )

    writer.writeheader()
    writer.writerows(high_earners)

print(f"Rows read: {len(employees)} | High earners: {len(high_earners)}")

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()

    users = response.json()

    # Print first 3 users
    for user in users[:3]:
        print(
            f"{user['id']} - "
            f"{user['name']} - "
            f"{user['email']}"
        )

    # Extract nested JSON fields safely
    parsed_users = []

    for user in users:
        parsed_users.append({
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "city": user.get("address", {}).get("city"),
            "company": user.get("company", {}).get("name")
        })

    # Save parsed users
    with open(DATA / "users.json", "w", encoding="utf-8") as file:
        json.dump(parsed_users, file, indent=4)

    print("Users saved successfully")

except requests.exceptions.Timeout:
    print("Error: Request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Connection failed")

except requests.exceptions.HTTPError as e:
    print("HTTP Error:", e)

except requests.exceptions.RequestException as e:
    print("Request failed:", e)

try:
    response = requests.get(
        url + "/9999",
        timeout=5
    )

    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        response.raise_for_status()
        print("Status code:", response.status_code)

except requests.exceptions.Timeout:
    print("Error: Request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Connection failed")

except requests.exceptions.RequestException as e:
    print("Request failed:", e)
