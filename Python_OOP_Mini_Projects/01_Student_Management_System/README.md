# Student Management System

## Project Description

The **Student Management System** is a console-based Python application developed using **Object-Oriented Programming (OOP)** principles. It provides an efficient way to manage student records, including adding, searching, updating, deleting, and displaying student information. The application uses CSV files for persistent data storage and incorporates exception handling for reliable execution.

---

## Features

* Add New Student
* Display All Students
* Search Student by ID
* Update Student Information
* Delete Student Record
* Calculate Average Marks
* Save Student Records to CSV
* Load Student Records from CSV
* Input Validation and Exception Handling

---

## OOP Concepts Used

### 1. Classes & Objects

* Person
* Student
* StudentManager
* FileHandler

### 2. Encapsulation

* Student data is protected using private/protected attributes.
* Getter and setter methods provide controlled access to data.

### 3. Inheritance

* `Student` inherits from the abstract `Person` class.

### 4. Abstraction

* Implemented using Python's `ABC` (Abstract Base Class) module.
* The `Person` class defines the common structure for student objects.

### 5. File Handling

* Student records are stored and retrieved using the `students.csv` file.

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
01_Student_Management_System
│
├── main.py
├── person.py
├── student.py
├── student_manager.py
├── file_handler.py
├── students.csv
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
========== Student Management System ==========
1. Add Student
2. Display Students
3. Search Student
4. Update Student
5. Delete Student
6. Calculate Average Marks
7. Save Records
8. Exit
```

---

## Sample CSV Format

```csv
Student ID,Name,Marks
S101,Anahita Singh,89
S102,Rahul Kumar,76
S103,Priya Sharma,92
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
* Menu-Driven Console Application Development

---

## Future Enhancements

* Student Grade Calculation
* Subject-wise Marks Management
* Attendance Tracking
* Student Performance Report
* Database Integration (SQLite/MySQL)
* User Authentication
* Graphical User Interface (GUI)

---

## Author

**Ava Acharya**
B.Tech Computer Science & Engineering Student
