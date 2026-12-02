"""
Assignment-3
UCS420 "Cognitive Computing"
Pandas

Requirements:  pip install pandas
For Q4 and Q5: download Iris.csv from
https://www.kaggle.com/datasets/uciml/iris
and keep it in the same folder as this file.
"""

import os
import pandas as pd

# ---------------------------------------------------------------------
# Q1. Create a dataset as follows in the table.
# ---------------------------------------------------------------------
print("=" * 60)
print("Q1: Create the dataset")
print("=" * 60)

data = {
    "Tid": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Refund": ["Yes", "No", "No", "Yes", "No", "No", "Yes", "No", "No", "No"],
    "Marital Status": ["Single", "Married", "Single", "Married", "Divorced",
                       "Married", "Divorced", "Single", "Married", "Single"],
    "Taxable Income": ["125K", "100K", "70K", "120K", "95K",
                       "60K", "220K", "85K", "75K", "90K"],
    "Cheat": ["No", "No", "No", "No", "Yes", "No", "No", "Yes", "No", "Yes"],
}
df = pd.DataFrame(data)
print(df)


# ---------------------------------------------------------------------
# Q2. Locate row 0, 4, 7 and 8 using the DataFrame.
# ---------------------------------------------------------------------
print("\n" + "=" * 60)
print("Q2: Rows 0, 4, 7 and 8")
print("=" * 60)

print(df.loc[[0, 4, 7, 8]])


# ---------------------------------------------------------------------
# Q3. Navigate the DataFrame.
# (End points are treated as inclusive, as in "include index 3".)
# ---------------------------------------------------------------------
print("\n" + "=" * 60)
print("Q3: Navigating the DataFrame")
print("=" * 60)

# 1. Select rows from index 3 to 7
print("1. Rows 3 to 7:")
print(df.iloc[3:8])

# 2. Select rows from index 4 to 8 and columns 2 to 4
print("\n2. Rows 4 to 8, columns 2 to 4:")
print(df.iloc[4:9, 2:5])

# 3. Select all rows with column index 1 to 3 (including 3)
print("\n3. All rows, columns 1 to 3:")
print(df.iloc[:, 1:4])


# ---------------------------------------------------------------------
# Q4. Read a csv file and display its first five rows.
# Dataset: https://www.kaggle.com/datasets/uciml/iris
# ---------------------------------------------------------------------
print("\n" + "=" * 60)
print("Q4: Read Iris.csv and show first five rows")
print("=" * 60)

iris_file = "Iris.csv"   # change the name/path if your file is different

if os.path.exists(iris_file):
    iris = pd.read_csv(iris_file)
    print(iris.head())

    # -----------------------------------------------------------------
    # Q5. From the csv file, delete row 4 and delete column 3.
    # -----------------------------------------------------------------
    print("\n" + "=" * 60)
    print("Q5: Delete row 4 and column 3")
    print("=" * 60)

    col_to_drop = iris.columns[3]          # column at position 3
    iris_modified = iris.drop(index=4).drop(columns=col_to_drop)
    print("Dropped row index 4 and column:", col_to_drop)
    print(iris_modified)
else:
    print("'{}' not found. Download it from Kaggle and place it in "
          "the same folder as this script.".format(iris_file))


# ---------------------------------------------------------------------
# Q6. Create a sample dataset (employees.csv) with employee information.
# ---------------------------------------------------------------------
print("\n" + "=" * 60)
print("Q6: Employees dataset")
print("=" * 60)

employees = pd.DataFrame({
    "Employee_ID": [101, 102, 103, 104, 105],
    "Name": ["Alice", "Bob", "Charlie", "Diana", "Edward"],
    "Department": ["HR", "IT", "IT", "Marketing", "Sales"],
    "Age": [29, 34, 41, 28, 38],
    "Salary": [50000, 70000, 65000, 55000, 60000],
    "Years_of_Experience": [4, 8, 10, 3, 12],
    "Joining_Date": ["2020-03-15", "2017-07-19", "2013-06-01",
                     "2021-02-10", "2010-11-25"],
    "Gender": ["Female", "Male", "Male", "Female", "Male"],
    "Bonus": [5000, 7000, 6000, 4500, 5000],
    "Rating": [4.5, 4.0, 3.8, 4.7, 3.5],
})
employees.to_csv("employees.csv", index=False)

emp = pd.read_csv("employees.csv")

# a) Shape of the DataFrame
print("a) Shape (rows, columns):", emp.shape)

# b) Summary: data types and non-null counts
print("\nb) Info:")
emp.info()

# c) Descriptive statistics
print("\nc) Descriptive statistics:")
print(emp.describe())

# d) First 5 rows and last 3 rows
print("\nd) First 5 rows:")
print(emp.head(5))
print("\nLast 3 rows:")
print(emp.tail(3))

# e) Statistics
print("\ne) Statistics:")
print("   i.   Average salary:", emp["Salary"].mean())
print("   ii.  Total bonus paid:", emp["Bonus"].sum())
print("   iii. Youngest employee's age:", emp["Age"].min())
print("   iv.  Highest performance rating:", emp["Rating"].max())

# f) Sort by Salary in descending order
print("\nf) Sorted by Salary (descending):")
print(emp.sort_values(by="Salary", ascending=False))


# g) Add a performance category column
def categorize(rating):
    if rating >= 4.5:
        return "Excellent"
    elif rating >= 4.0:
        return "Good"
    else:
        return "Average"


emp["Performance"] = emp["Rating"].apply(categorize)
print("\ng) With Performance category:")
print(emp[["Name", "Rating", "Performance"]])

# h) Identify missing values
print("\nh) Missing values per column:")
print(emp.isnull().sum())

# i) Rename Employee_ID to ID
emp = emp.rename(columns={"Employee_ID": "ID"})
print("\ni) Columns after renaming:", list(emp.columns))

# j) Find employees
print("\nj) Employees with more than 5 years of experience:")
print(emp[emp["Years_of_Experience"] > 5])

print("\n   Employees in the IT department:")
print(emp[emp["Department"] == "IT"])

print("\n   IT employees with more than 5 years of experience:")
print(emp[(emp["Years_of_Experience"] > 5) & (emp["Department"] == "IT")])

# k) Add Tax column (10% of Salary)
emp["Tax"] = emp["Salary"] * 0.10
print("\nk) With Tax column:")
print(emp[["ID", "Name", "Salary", "Tax"]])

# l) Save the modified DataFrame to a new CSV file
emp.to_csv("employees_modified.csv", index=False)
print("\nl) Saved to employees_modified.csv")
