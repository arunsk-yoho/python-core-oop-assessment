import csv

def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)

    if "cap" in options:
        result = min(result, options["cap"])

    return result

class InvalidSalaryError(Exception):
    pass

class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Name: {self.name}, salary: {self.salary}"

class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return (
            f"name: {self.name}, "
            f"Salary: {self.salary}, "
            f"Team Size: {self.team_size}"
        )

with open("employees.csv", "r", newline="") as file:
    reader = csv.DictReader(file)
    Employees = list(reader)

for employee in Employees:
    employee["salary"] = int(employee["salary"])

above_50000 = [
    employee["name"]
    for employee in Employees
    if employee["salary"] > 50000
]

print("Above 50000:", above_50000)

salaries = list(map(
    lambda salary: salary * 1.10,
    [employee["salary"] for employee in Employees]
))

print("Salaries after 10% raise:", salaries)

chennai_employees = list(filter(
    lambda employee: employee["city"] =="Chennai",
    Employees
))

print("Chennai:", [
    employee["name"] for employee in chennai_employees
])

print("\nLoop demonstration:")

salaries = [30000, 0, 45000, 90000, 60000]

for salary in salaries:

    if salary == 0:
        continue
    if salary > 85000:
        break

    print("Salary:", salary)

print("\nBonus:", bonus(30000, 0.1, 500, 1000, cap=4000))

employee = Employee("Arun", 30000)

print("\nEmployee Details:", employee.get_details())
print("Annual Salary:", employee.annual_salary())

Manager = Manager("Rahul", 90000, 5)

print("Manager Details:", Manager.get_details())

try:
    invalid_Employee = Employee("Test", -500)

except InvalidSalaryError as error:
    print("Error:", error)

finally:
    print("Transaction finished")