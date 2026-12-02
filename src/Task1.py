import csv
from pathlib import Path

# 1. Bonus function
def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)

    if "cap" in options:
        result = min(result, options["cap"])

    return result


# 2. Custom exception
class InvalidSalaryError(Exception):
    pass


# 3. Employee class
class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(
                f"Invalid salary: {salary}"
            )

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"{self.name} - Salary: {self.salary}"


# 4. Manager class
class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return (
            f"{super().get_details()}"
            f" - Team size: {self.team_size}"
        )


# 5. Read employee data
file_path = (
    Path(__file__).resolve().parents[1]
    / "data" / "employees.csv"
)

with open(file_path, "r") as file:
    employees = list(csv.DictReader(file))

for emp in employees:
    emp["salary"] = int(emp["salary"])


# 6. List comprehension
high_earners = [
    emp["name"]
    for emp in employees
    if emp["salary"] > 50000
]

print("Above 50000:", high_earners)


# 7. Map and lambda - 10% raise
raised_salaries = list(
    map(lambda emp: round(emp["salary"] * 1.1, 2),
        employees)
)

print("After 10% raise:", raised_salaries)


# 8. Filter Chennai employees
chennai = list(
    filter(lambda emp: emp["city"] == "Chennai",
           employees)
)

print("Chennai:", [emp["name"] for emp in chennai])


# 9. Bonus demonstration
print("Bonus:", bonus(50000))
print("Bonus with extras:",
      bonus(50000, 0.1, 1000, 500))
print("Capped bonus:",
      bonus(50000, 0.1, 1000, cap=5500))


# 10. Employee and Manager demonstration
employee = Employee("Arun", 30000)
manager = Manager("Divya", 75000, 5)

print("Annual salary:", employee.annual_salary())
print("Employee:", employee.get_details())
print("Manager:", manager.get_details())


# 11. Continue and break
print("\nLoop demonstration:")

# Extra zero salary for testing continue
test_employees = [
    {"name": "Test", "salary": 0}
] + employees

for emp in test_employees:
    if emp["salary"] == 0:
        print("Skipping zero salary")
        continue

    if emp["salary"] > 85000:
        print("Stopping at:", emp["name"])
        break

    print(emp["name"], emp["salary"])


# 12. Exception handling
try:
    invalid_employee = Employee("Test", -500)

except InvalidSalaryError as e:
    print("Error:", e)

finally:
    print("Transaction finished")


