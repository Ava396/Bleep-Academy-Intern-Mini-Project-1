# Library Management System

## Project Description

The **Library Management System** is a console-based Python application developed using **Object-Oriented Programming (OOP)** principles. It helps manage library records by allowing users to add, search, issue, return, delete, and display books. The application stores book information in CSV format, ensuring data persistence between program executions.

---

## Features

* Add New Book
* Display All Books
* Search Book by ID
* Issue Book
* Return Book
* Delete Book Record
* Save Book Records to CSV
* Load Book Records from CSV
* Input Validation and Exception Handling

---

## OOP Concepts Used

### 1. Classes & Objects

* LibraryItem
* Book
* LibraryManager
* FileHandler

### 2. Encapsulation

* Book information is protected using private/protected attributes.
* Getter and setter methods provide controlled access to book data.

### 3. Inheritance

* `Book` inherits from the abstract `LibraryItem` class.

### 4. Abstraction

* Implemented using Python's `ABC` (Abstract Base Class) module.
* The `LibraryItem` class defines the common structure for all library items.

### 5. File Handling

* Book records are stored and retrieved using the `books.csv` file.

### 6. Exception Handling

* Handles invalid user input.
* Handles file reading and writing errors.
* Prevents program crashes due to runtime exceptions.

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
02_Library_Management_System
│
├── main.py
├── library_item.py
├── book.py
├── library_manager.py
├── file_handler.py
├── books.csv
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
========== Library Management System ==========
1. Add Book
2. Display Books
3. Search Book
4. Issue Book
5. Return Book
6. Delete Book
7. Save Records
8. Exit
```

---

## Sample CSV Format

```csv
Book ID,Title,Author,Available
B101,Python Programming,Guido van Rossum,True
B102,Data Structures,Mark Allen Weiss,True
B103,Clean Code,Robert C. Martin,False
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
* CRUD (Create, Read, Update, Delete) Operations
* Library Record Management
* Menu-Driven Console Application Development

---

## Future Enhancements

* Fine Calculation
* Book Reservation System
* Member Management
* Due Date Tracking
* Book Categories
* Database Integration (SQLite/MySQL)
* User Authentication
* Graphical User Interface (GUI)

---

## Author

**Ava Acharya**
B.Tech Computer Science & Engineering Student
