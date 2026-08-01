# Employee Payroll System

## Project Description

The **Employee Payroll System** is a console-based Python application developed using **Object-Oriented Programming (OOP)** principles. It is designed to manage employee records, calculate salaries, generate payslips, and maintain payroll information efficiently. Employee data is stored in CSV format to ensure persistent storage across multiple program executions.

---

## Features

* Add New Employee
* Display All Employees
* Search Employee by Employee ID
* Calculate Employee Salary
* Generate Payslip
* Save Employee Records to CSV
* Load Employee Records from CSV
* Input Validation and Exception Handling

---

## OOP Concepts Used

### 1. Classes & Objects

* Employee
* FullTimeEmployee
* PayrollManager
* FileHandler

### 2. Encapsulation

* Employee details and salary information are protected using private/protected attributes.
* Getter and setter methods provide controlled access to employee data.

### 3. Inheritance

* `FullTimeEmployee` inherits from the abstract `Employee` class.

### 4. Abstraction

* Implemented using Python's `ABC` (Abstract Base Class) module.
* The `Employee` class defines the common structure for employee-related operations.

### 5. File Handling

* Employee records are stored and retrieved using the `employees.csv` file.

### 6. Exception Handling

* Handles invalid user input.
* Handles file reading and writing errors.
* Prevents runtime crashes caused by unexpected exceptions.

---

## Technologies Used

* Python 3
* Object-Oriented Programming (OOP)
* CSV Module
* ABC Module
* File Handling

---

## Project Structure

```text
04_Employee_Payroll_System
│
├── main.py
├── employee.py
├── full_time_employee.py
├── payroll_manager.py
├── file_handler.py
├── employees.csv
├── README.md
└── screenshots/
```

---

## How to Run

1. Open the project folder in Visual Studio Code.
2. Open the integrated terminal.
3. Run the following command:

```bash
python main.py
```

---

## Sample Menu

```text
========== Employee Payroll System ==========
1. Add Employee
2. Display Employees
3. Search Employee
4. Calculate Salary
5. Generate Payslip
6. Save Records
7. Exit
```

---

## Sample CSV Format

```csv
Employee ID,Employee Name,Basic Salary
E101,Anahita Singh,50000
E102,Rahul Kumar,42000
E103,Priya Sharma,55000
```

---

## Learning Outcomes

This project demonstrates practical implementation of:

* Object-Oriented Programming (OOP)
* Encapsulation
* Inheritance
* Abstraction
* Payroll Management
* Salary Calculation
* File Handling with CSV
* Exception Handling
* Menu-Driven Console Application Development

---

## Future Enhancements

* Employee Attendance Management
* Leave Management System
* Income Tax Calculation
* Bonus and Incentive Management
* PDF Payslip Generation
* Database Integration (SQLite/MySQL)
* User Authentication
* Graphical User Interface (GUI)

---

## Author

**Ava Acharya**
B.Tech Computer Science & Engineering Student
