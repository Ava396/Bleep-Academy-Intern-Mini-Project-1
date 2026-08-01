# Bank Account Management System

## Project Description

The **Bank Account Management System** is a console-based Python application developed using **Object-Oriented Programming (OOP)** principles. It enables users to create and manage bank accounts, perform deposits and withdrawals, check account balances, and maintain transaction records. Account data is stored in CSV format to ensure persistent storage across program executions.

---

## Features

* Create New Bank Account
* Display All Accounts
* Search Account by Account Number
* Deposit Money
* Withdraw Money
* Check Account Balance
* Save Account Records to CSV
* Load Account Records from CSV
* Input Validation and Exception Handling

---

## OOP Concepts Used

### 1. Classes & Objects

* Account
* SavingsAccount
* BankManager
* FileHandler

### 2. Encapsulation

* Account details and balance are protected using private/protected attributes.
* Getter and setter methods provide controlled access to account information.

### 3. Inheritance

* `SavingsAccount` inherits from the abstract `Account` class.

### 4. Abstraction

* Implemented using Python's `ABC` (Abstract Base Class) module.
* The `Account` class defines the common structure for different account types.

### 5. File Handling

* Account records are stored and retrieved using the `accounts.csv` file.

### 6. Exception Handling

* Handles invalid user input.
* Prevents invalid transactions such as insufficient balance.
* Handles file reading and writing errors.
* Prevents runtime crashes due to unexpected exceptions.

---

## Technologies Used

* Python 3
* Object-Oriented Programming (OOP)
* CSV Module
* ABC Module
* File Handling

---

## Project Structure

```text id="z7k6w2"
03_Bank_Account_Management_System
│
├── main.py
├── account.py
├── savings_account.py
├── bank_manager.py
├── file_handler.py
├── accounts.csv
├── README.md
└── screenshots/
```

---

## How to Run

1. Open the project folder in Visual Studio Code.
2. Open the integrated terminal.
3. Run the following command:

```bash id="y4xtqf"
python main.py
```

---

## Sample Menu

```text id="ysj9p8"
========== Bank Account Management System ==========
1. Create Account
2. Display Accounts
3. Search Account
4. Deposit Money
5. Withdraw Money
6. Check Balance
7. Save Records
8. Exit
```

---

## Sample CSV Format

```csv id="x3af0t"
Account Number,Holder Name,Balance
1001,Anahita Singh,15000
1002,Rahul Kumar,8500
1003,Priya Sharma,12000
```

---

## Learning Outcomes

This project demonstrates practical implementation of:

* Object-Oriented Programming (OOP)
* Encapsulation
* Inheritance
* Abstraction
* File Handling with CSV
* Exception Handling
* Banking Transaction Management
* CRUD (Create, Read, Update, Delete) Operations
* Menu-Driven Console Application Development

---

## Future Enhancements

* Current and Savings Account Types
* Transaction History
* Interest Calculation
* Fund Transfer Between Accounts
* PIN-Based Authentication
* Database Integration (SQLite/MySQL)
* Graphical User Interface (GUI)

---

## Author

**Ava Acharya**
B.Tech Computer Science & Engineering Student
