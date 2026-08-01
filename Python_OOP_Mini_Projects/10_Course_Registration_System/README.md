# Course Registration System

## Project Description

The **Course Registration System** is a console-based Python application developed using **Object-Oriented Programming (OOP)** principles. It allows users to manage course records by adding, searching, updating, deleting, and displaying course information. The application stores course data in CSV format, ensuring persistent storage and easy data management across multiple program executions.

---

## Features

* Add New Course
* Display All Courses
* Search Course by Course ID
* Update Course Details
* Delete Course Record
* Save Course Records to CSV
* Load Course Records from CSV
* Input Validation and Exception Handling

---

## OOP Concepts Used

### Classes & Objects

* Course
* OnlineCourse
* CourseManager
* FileHandler

### Encapsulation

* Course information is protected using private/protected attributes.
* Getter and setter methods provide controlled access to course details.

### Inheritance

* `OnlineCourse` inherits from the abstract `Course` class.

### Abstraction

* Implemented using Python's `ABC` (Abstract Base Class) module.
* The `Course` class defines the common structure for course management.

### File Handling

* Course records are stored in and loaded from the `courses.csv` file.

### Exception Handling

* Handles invalid user input.
* Handles file reading and writing errors.
* Prevents unexpected runtime crashes.

---

## Technologies Used

* Python 3
* Object-Oriented Programming (OOP)
* CSV Module
* ABC Module
* File Handling

---

## Project Structure

```text id="0r4lkg"
10_Course_Registration_System
│
├── main.py
├── course.py
├── online_course.py
├── course_manager.py
├── file_handler.py
├── courses.csv
├── README.md
└── screenshots/
```

---

## How to Run

1. Open the project folder in Visual Studio Code.
2. Open the integrated terminal.
3. Execute the following command:

```bash id="dh92bq"
python main.py
```

---

## Sample Menu

```text id="4q7rje"
========== Course Registration System ==========
1. Add Course
2. Display Courses
3. Search Course
4. Update Course
5. Delete Course
6. Save Records
7. Exit
```

---

## Sample CSV Format

```csv id="2tv8jf"
Course ID,Course Name,Instructor,Duration
C101,Python Programming,John Smith,8 Weeks
C102,Data Structures,Jane Doe,10 Weeks
C103,Database Management,Michael Brown,12 Weeks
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

* Student Enrollment
* Attendance Management
* Course Completion Tracking
* Certificate Generation
* Faculty Management
* Database Integration (SQLite/MySQL)
* User Authentication
* Graphical User Interface (GUI)

---

## Author

**Ava Acharya**
B.Tech Computer Science & Engineering Student
