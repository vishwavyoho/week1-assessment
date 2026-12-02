#!/usr/bin/env python
# coding: utf-8

# # Week 1 - Weekly Assessment
# ## Task 3 - NumPy, Pandas and Matplotlib
# 
# ### Part A - NumPy Student Marks Analysis
# 

# In[8]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


# In[9]:


marks = np.array([
    [80, 75, 90],
    [65, 70, 85],
    [90, 85, 95],
    [70, 80, 75]
])

print("Marks:")
print(marks)

print("Shape:", marks.shape)


# In[10]:


student_avg = np.mean(marks, axis=1)

print("Student averages:", np.round(student_avg, 2))


# In[11]:


subject_avg = np.mean(marks, axis=0)

print("Subject averages:", subject_avg)


# In[12]:


grace_marks = marks + 5

print("After adding 5 grace marks:")
print(grace_marks)


# In[13]:


weights = np.array([0.3, 0.3, 0.4])

weighted_scores = np.dot(marks, weights)

print("Weighted scores:", weighted_scores)


# ### NumPy Analysis Findings
# 
# - Student 3 achieved the highest average of 90 marks.
# - Subject 3 achieved the highest average of 86.25 marks.
# - Broadcasting increased every subject mark by 5.
# - Student 3 achieved the highest weighted score of 90.5.
# 

# 

# In[14]:


plt.figure(figsize=(7, 4))

students = ["Student 1", "Student 2",
            "Student 3", "Student 4"]

plt.bar(students, student_avg, color="steelblue",
        label="Average marks")

plt.title("Student Average Marks")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.legend()
plt.tight_layout()
plt.show()


# ## Part B - Pandas Employee Data Exploration

# In[15]:


ROOT = Path.cwd()

if not (ROOT / "data").exists():
    ROOT = ROOT.parent

DATA = ROOT / "data"
REPORTS = ROOT / "reports"

df = pd.read_csv(DATA / "employees.csv")

df


# In[16]:


df.info()


# In[17]:


df.describe()


# In[18]:


df.loc[0:2, ["name", "department", "salary"]]


# In[19]:


df.iloc[0:3, 0:3]


# In[20]:


high_salary = df[df["salary"] > 50000]

high_salary


# In[21]:


chennai_employees = df[df["city"] == "Chennai"]

chennai_employees


# In[22]:


get_ipython().run_line_magic('timeit', 'df[df["salary"] > 50000]')


# ### Pandas Exploration Findings
# 
# - The dataset contains 8 employees and 5 columns.
# - The average employee salary is Rs. 58,500.
# - The highest salary is Rs. 90,000.
# - Five employees earn above Rs. 50,000.
# - Four employees are located in Chennai.
# - The original dataset contains no missing values.
# 

# ## Part C - Creating Department and Dirty Employee Data

# In[23]:


departments = pd.DataFrame({
    "department": ["Sales", "HR", "IT", "Finance", "Marketing"],
    "head": ["Ramesh", "Lakshmi", "Ravi", "Kumar", "Sneha"],
    "budget": [300000, 200000, 500000, 400000, 250000]
})

departments.to_csv(DATA / "departments.csv", index=False)

departments


# In[26]:


dirty_df = df.copy()

# Introduce two missing salaries
dirty_df.loc[1, "salary"] = np.nan
dirty_df.loc[5, "salary"] = np.nan

# Add one duplicate row
dirty_df = pd.concat(
    [dirty_df, dirty_df.iloc[[0]]],
    ignore_index=True
)

# Save dirty data
dirty_df.to_csv(DATA / "employees_dirty.csv", index=False)

dirty_df


# In[27]:


dirty_df = pd.read_csv(DATA / "employees_dirty.csv")

print("Shape:", dirty_df.shape)

print("\nMissing values:")
print(dirty_df.isnull().sum())

print("\nDuplicate rows:", dirty_df.duplicated().sum())


# ## Part D - Data Cleaning
# 
# - Remove duplicate records.
# - Fill missing salaries using the median.
# - Correct column data types.
# - Verify the cleaned dataset.
# 

# In[28]:


clean_df = dirty_df.copy()

clean_df = clean_df.drop_duplicates().reset_index(drop=True)

print("Rows after removing duplicates:", len(clean_df))


# In[29]:


median_salary = clean_df["salary"].median()

print("Median salary:", median_salary)

clean_df["salary"] = clean_df["salary"].fillna(median_salary)

clean_df


# In[30]:


clean_df["id"] = clean_df["id"].astype(int)
clean_df["salary"] = clean_df["salary"].astype(int)

clean_df["name"] = clean_df["name"].astype("string")
clean_df["department"] = clean_df["department"].astype("string")
clean_df["city"] = clean_df["city"].astype("string")

print(clean_df.dtypes)


# In[31]:


print("Cleaned shape:", clean_df.shape)

print("\nMissing values:")
print(clean_df.isnull().sum())

print("\nDuplicate rows:", clean_df.duplicated().sum())

clean_df


# In[32]:


clean_df.to_csv(DATA / "employees_cleaned.csv", index=False)

print("Cleaned employee data saved successfully")


# ### Data Cleaning Findings
# 
# - The dirty dataset contained 9 employee records.
# - One duplicate record was removed.
# - Two missing salaries were filled using the median of Rs. 64,000.
# - Column data types were corrected.
# - The cleaned dataset contains 8 employees with no missing values or duplicates.
# - Imputed salaries are estimates, not actual employee salaries.
# 

# ## Part E - Groupby, Aggregation and Merging

# In[33]:


dept_summary = clean_df.groupby("department").agg(
    headcount=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
).reset_index()

dept_summary["average_salary"] = dept_summary["average_salary"].round(2)

dept_summary


# In[34]:


counts = clean_df.groupby("department")["id"].count()

print(
    f"Headcount: Sales {counts['Sales']} | "
    f"HR {counts['HR']} | "
    f"IT {counts['IT']} | "
    f"Finance {counts['Finance']}"
)


# In[35]:


dept_df = pd.read_csv(DATA / "departments.csv")

dept_df


# ### Inner Join

# In[36]:


inner_join = pd.merge(
    clean_df,
    dept_df,
    on="department",
    how="inner"
)

print("Inner join rows:", len(inner_join))

inner_join


# ### Left Join

# In[37]:


left_join = pd.merge(
    clean_df,
    dept_df,
    on="department",
    how="left"
)

print("Left join rows:", len(left_join))

left_join


# ### Outer Join

# In[38]:


outer_join = pd.merge(
    clean_df,
    dept_df,
    on="department",
    how="outer",
    indicator=True
)

print("Outer join rows:", len(outer_join))

outer_join


# In[39]:


no_employees = outer_join[
    outer_join["_merge"] == "right_only"
]

print("Departments with no employees:")

no_employees[["department", "head", "budget"]]


# In[40]:


print("Inner join:", len(inner_join))
print("Left join:", len(left_join))
print("Outer join:", len(outer_join))


# ### Groupby and Merging Findings
# 
# - IT has the highest headcount with 3 employees.
# - Finance has the highest average salary of Rs. 90,000.
# - Sales has the lowest average salary of Rs. 47,000.
# - Inner and left joins return 8 employee records.
# - Outer join returns 9 records.
# - Marketing is the only department without employees.
# - Salary statistics include two median-imputed salaries.
# 

# ## Part F - Matplotlib Data Visualization

# In[41]:


REPORTS.mkdir(parents=True, exist_ok=True)

plt.rcParams["figure.figsize"] = (8, 5)
plt.rcParams["font.size"] = 11


# ### Chart 1 - Department Headcount

# In[42]:


plt.figure()

plt.bar(
    dept_summary["department"],
    dept_summary["headcount"],
    color="steelblue",
    edgecolor="black",
    label="Employees"
)

plt.title("Employee Headcount by Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.yticks(range(0, 5))
plt.legend()
plt.tight_layout()

plt.savefig(REPORTS / "bar_chart.png", dpi=300)
plt.show()


# 
# **Insight:** IT has the highest headcount with 3 employees, while Finance has the lowest with 1 employee.
# 

# ### Chart 2 - Employee Salary Distribution

# In[43]:


plt.figure()

plt.hist(
    clean_df["salary"],
    bins=5,
    color="steelblue",
    edgecolor="black",
    label="Salary frequency"
)

plt.title("Employee Salary Distribution")
plt.xlabel("Monthly Salary (Rs.)")
plt.ylabel("Number of Employees")
plt.legend()
plt.tight_layout()

plt.savefig(REPORTS / "histogram.png", dpi=300)
plt.show()


# **Insight:** The largest salary group is between Rs. 54,000 and Rs. 66,000, containing 3 employees.

# ### Chart 3 - Employee ID vs Salary

# In[45]:


plt.figure()

plt.scatter(
    clean_df["id"],
    clean_df["salary"],
    color="steelblue",
    edgecolor="black",
    s=100,
    label="Employee salary"
)

plt.title("Employee ID vs Monthly Salary")
plt.xlabel("Employee ID")
plt.ylabel("Monthly Salary (Rs.)")
plt.xticks(clean_df["id"])
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(REPORTS / "scatter_plot.png", dpi=300)
plt.show()



# **Insight:** Employee ID 5 has the highest salary of Rs. 90,000, and employee ID 1 has the lowest salary of Rs. 30,000.

# ### Chart 4 - Sorted Employee Salaries
# 

# In[46]:


sorted_df = clean_df.sort_values("salary")

plt.figure()

plt.plot(
    sorted_df["name"],
    sorted_df["salary"],
    color="steelblue",
    marker="o",
    linewidth=2,
    label="Monthly salary"
)

plt.title("Employee Salaries in Ascending Order")
plt.xlabel("Employee Name")
plt.ylabel("Monthly Salary (Rs.)")
plt.xticks(rotation=45)
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(REPORTS / "line_chart.png", dpi=300)
plt.show()


# **Insight:** Employee salaries range from Rs. 30,000 to Rs. 90,000, with a difference of Rs. 60,000 between the lowest and highest salaries.
# 

# In[47]:


print("Saved chart files:")

for file in sorted(REPORTS.glob("*.png")):
    print(file.name)


# ### Visualization Findings
# 
# - IT has the highest employee headcount.
# - Most frequent salary range is Rs. 54,000 to Rs. 66,000.
# - Karthik earns the highest salary of Rs. 90,000.
# - Arun earns the lowest salary of Rs. 30,000.
# - Two salaries were estimated using median imputation.
# - All four charts are saved as PNG files in the reports folder.
# 

# 
