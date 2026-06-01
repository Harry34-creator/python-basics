import pandas as pd

data = {
    'Name': ['John', 'Mary', 'Bob', 'Sarah', 'Tom', 'Lisa'],
    'Department': ['IT', 'Marketing', 'Sales', 'IT', 'Finance', 'Marketing'],
    'Age': [30, 40, 25, 35, 45, 28],
    'Gender': ['Male', 'Female', 'Male', 'Female', 'Male', 'Female'],
    'Salary': [50000, 60000, 45000, 55000, 70000, 55000],
    'Experience': [3, 7, 2, 5, 10, 4]}

employee_df = pd.DataFrame(data)

task1 = employee_df.iloc[:3]
print("Task 1 – First 3 rows:")
print(task1)

task2 = employee_df.loc[employee_df['Department'] == 'Marketing']
print("Task 2 – Marketing department:")
print(task2)

task3 = employee_df.iloc[:4, [2, 3]]
print("Task 3 – Age & Gender for first 4 rows:")
print(task3)

task4 = employee_df.loc[employee_df['Gender'] == 'Male', ['Salary', 'Experience']]
print("Task 4 – Salary & Experience for Male employees:")
print(task4)