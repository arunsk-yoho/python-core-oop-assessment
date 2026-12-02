#!/usr/bin/env python
# coding: utf-8

# In[6]:


import pandas as pd
import numpy as np
import os

# 1. Load employee dataset
df = pd.read_csv("../data/employees.csv")

print("EMPLOYEE DATA ANALYSIS")
print("======================")

# 2. Display first records
print("\nFirst 5 Employees:")
print(df.head())

# 3. Dataset information
print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())

# 4. Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# 5. Chennai employee analysis
chennai_employees = df[df["city"] == "Chennai"]

print("\nChennai Employees:")
print(chennai_employees)

# 6. Department analysis
print("\nDepartment Count:")
print(df["department"].value_counts())

# 7. Salary analysis using NumPy
salary_array = np.array(df["salary"])

print("\nSalary Analysis:")
print("Total Salary:", np.sum(salary_array))
print("Minimum Salary:", np.min(salary_array))
print("Maximum Salary:", np.max(salary_array))
print("Average Salary:", np.mean(salary_array))

# 8. Highest paid employee
highest_paid = df.loc[df["salary"].idxmax()]

print("\nHighest Paid Employee:")
print(highest_paid)

# 9. Save reports
os.makedirs("../reports", exist_ok=True)

df.describe().to_csv("../reports/employee_summary.csv")
chennai_employees.to_csv(
    "../reports/chennai_employees.csv", index=False
)

print("\nReports saved successfully!")

# 10. Five-line findings
print("\nFINDINGS:")
print("1. Total Employees:", len(df))
print("2. Average Salary:", df["salary"].mean())
print("3. Highest Salary:", df["salary"].max())
print("4. Chennai Employees:", len(chennai_employees))
print("5. Departments:", df["department"].nunique())


# In[2]:


print(df.columns.tolist())


# In[3]:


print(df.columns.tolist())


# In[5]:


get_ipython().run_line_magic('timeit', 'df["salary"].mean()')


# In[ ]:




