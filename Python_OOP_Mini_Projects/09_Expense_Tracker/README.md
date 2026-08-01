# Expense Tracker

## Project Description

The **Expense Tracker** is a console-based Python application developed using **Object-Oriented Programming (OOP)** principles. It helps users record, manage, and monitor daily expenses efficiently. The application allows users to add, search, display, and delete expense records while storing data in CSV format for persistent storage across multiple program executions.

---

## Features

* Add New Expense
* Display All Expenses
* Search Expense by Expense ID
* Delete Expense Record
* Calculate Total Expenses
* Save Expense Records to CSV
* Load Expense Records from CSV
* Input Validation and Exception Handling

---

## OOP Concepts Used

### 1. Classes & Objects

* Expense
* DailyExpense
* ExpenseManager
* FileHandler

### 2. Encapsulation

* Expense details are protected using private/protected attributes.
* Getter and setter methods provide controlled access to expense information.

### 3. Inheritance

* `DailyExpense` inherits from the abstract `Expense` class.

### 4. Abstraction

* Implemented using Python's `ABC` (Abstract Base Class) module.
* The `Expense` class defines the common structure for expense records.

### 5. File Handling

* Expense records are stored and retrieved using the `expenses.csv` file.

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

```text id="h7wp0k"
09_Expense_Tracker
│
├── main.py
├── expense.py
├── daily_expense.py
├── expense_manager.py
├── file_handler.py
├── expenses.csv
├── README.md
└── screenshots/
```

---

## How to Run

1. Open the project folder in Visual Studio Code.
2. Open the integrated terminal.
3. Run the following command:

```bash id="v1ynp5"
python main.py
```

---

## Sample Menu

```text id="0i2pj8"
========== Expense Tracker ==========
1. Add Expense
2. Display Expenses
3. Search Expense
4. Delete Expense
5. Calculate Total Expenses
6. Save Records
7. Exit
```

---

## Sample CSV Format

```csv id="7kj9cn"
Expense ID,Category,Amount,Date
E101,Food,350,31-07-2026
E102,Transport,150,01-08-2026
E103,Shopping,1200,02-08-2026
```

---

## Learning Outcomes

This project demonstrates practical implementation of:

* Object-Oriented Programming (OOP)
* Encapsulation
* Inheritance
* Abstraction
* Expense Management
* CRUD (Create, Read, Update, Delete) Operations
* File Handling with CSV
* Exception Handling
* Menu-Driven Console Application Development

---

## Future Enhancements

* Monthly Expense Reports
* Expense Categories with Analytics
* Budget Planning and Alerts
* Data Visualization with Charts
* Export Reports to PDF/Excel
* Database Integration (SQLite/MySQL)
* User Authentication
* Graphical User Interface (GUI)

---

## Author

**Ava Acharya**
B.Tech Computer Science & Engineering Student
