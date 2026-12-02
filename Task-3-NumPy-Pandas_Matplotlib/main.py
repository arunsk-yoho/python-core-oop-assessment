
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

# Create output folder
os.makedirs("output", exist_ok=True)

# Load employee dataset
df = pd.read_csv("data/employees.csv")

print("\n===== EMPLOYEE DATA =====")
print(df.head())

# NUMPY ANALYSIS
print("\n===== NUMPY ANALYSIS =====")

salary = np.array(df["salary"])

print("Average Salary:", np.mean(salary))
print("Maximum Salary:", np.max(salary))
print("Minimum Salary:", np.min(salary))
print("Median Salary:", np.median(salary))
print("Total Salary:", np.sum(salary))

# PANDAS ANALYSIS
print("\n===== PANDAS ANALYSIS =====")

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDepartment-wise Employee Count:")
print(df.groupby("department").size())

print("\nDepartment-wise Average Salary:")
print(df.groupby("department")["salary"].mean())

print("\nEmployees Earning Above Average Salary:")
high_earners = df[df["salary"] > df["salary"].mean()]
print(high_earners)

# Save analysis results
high_earners.to_csv("output/high_earners.csv", index=False)

df.groupby("department")["salary"].mean().to_csv(
    "output/department_salary.csv"
)

# MATPLOTLIB VISUALIZATIONS

# 1. Salary Distribution
plt.figure(figsize=(8, 5))
plt.hist(df["salary"], bins=5)
plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.tight_layout()
plt.savefig("output/salary_distribution.png")
plt.close()

# 2. Department Employee Count
plt.figure(figsize=(8, 5))
df["department"].value_counts().plot(kind="bar")
plt.title("Department Employee Count")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.tight_layout()
plt.savefig("output/department_count.png")
plt.close()

# 3. Average Salary by Department
plt.figure(figsize=(8, 5))
df.groupby("department")["salary"].mean().plot(kind="bar")
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.tight_layout()
plt.savefig("output/average_salary.png")
plt.close()

# 4. City-wise Employee Count
plt.figure(figsize=(8, 5))
df["city"].value_counts().plot(kind="bar")
plt.title("City-wise Employee Count")
plt.xlabel("City")
plt.ylabel("Number of Employees")
plt.tight_layout()
plt.savefig("output/city_employee_count.png")
plt.close()

# 5. Employee ID vs Salary
plt.figure(figsize=(8, 5))
plt.scatter(df["id"], df["salary"])
plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.tight_layout()
plt.savefig("output/employee_salary_scatter.png")
plt.close()

print("\nAll analysis completed successfully!")
print("Five visualizations created successfully!")
print("Output files saved successfully!")
