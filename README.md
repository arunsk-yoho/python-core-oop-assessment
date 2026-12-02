Python Core, OOP and Error Handling Assessment

Project Overview

This project demonstrates Python Core concepts, Object_Oriented Programming (OOP), inheritance custom exceptions, and data processing using employee information stored in a CSV file 

Project Structure

python-core-oop-assessment/
|
|--- employees.csv
|--- main.py
|--- README.md

Technologies Used

* python 3
* CSV Module 
* Functions and Lambda
* Object-Oriented Programming
* Exception Handling

1.Functions

* Created a bonus() function.
* Used default arguments, *args, and **kwargs.
* Implemented bonus limits using the cap option.

2.Object-Oriented Programming

* Created an Employee class.
* Implemented annual_salary() and get_details()methods.
* Created a Manager class using inheritance. 
* Used super() to initialize the parent class.

3.Custom Exception Handling

* Created INvalidSalaryError.
* Raised an exception for negative salaries.
* Handled errors using try,except, and finally.

4. Data Processing

* Read employeerecords from employees.csv.
* Used list comprehension to find employees earning above 50000.
* Used map() and lambda to calculate a 10% salary increase.
* Used filter() to select Chennai employees.

5.Loop Control

* Used continue to skip zero salaries.
* used break to stop when salary exceeds 85000.

How to Run

1. Clonethe repository.
2. Open the project folder in VS code.
3. Ensure Python is installed.
4. Run the following command.

python main.py

Expected Output

Above 50000: ['Rahul', 'Divya', 'Karthik', 'Meena', 'Suresh']

Chennai: ['Arun', 'Priya', 'Divya', 'Suresh']

Error: Invalid salary: -500
Transaction finished

Learning Outcome 

This assessment demonstrates practical knowledge of python programming, functions, OOP principles,inheritance,exception handling, lambda expressions, and CSV data processing.