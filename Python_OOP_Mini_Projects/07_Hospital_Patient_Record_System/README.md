# Hospital Patient Record System

## Project Description

The **Hospital Patient Record System** is a console-based Python application developed using **Object-Oriented Programming (OOP)** principles. It enables efficient management of patient records by allowing users to add, search, update, delete, and display patient information. The application stores patient records in CSV format, ensuring persistent storage and easy data retrieval.

---

## Features

* Add New Patient
* Display All Patient Records
* Search Patient by Patient ID
* Update Patient Information
* Delete Patient Record
* Save Patient Records to CSV
* Load Patient Records from CSV
* Input Validation and Exception Handling

---

## OOP Concepts Used

### 1. Classes & Objects

* Patient
* InPatient
* HospitalManager
* FileHandler

### 2. Encapsulation

* Patient information is protected using private/protected attributes.
* Getter and setter methods provide controlled access to patient data.

### 3. Inheritance

* `InPatient` inherits from the abstract `Patient` class.

### 4. Abstraction

* Implemented using Python's `ABC` (Abstract Base Class) module.
* The `Patient` class defines the common structure for patient records.

### 5. File Handling

* Patient records are stored and retrieved using the `patients.csv` file.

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

```text id="e0x2pn"
07_Hospital_Patient_Record_System
│
├── main.py
├── patient.py
├── inpatient.py
├── hospital_manager.py
├── file_handler.py
├── patients.csv
├── README.md
└── screenshots/
```

---

## How to Run

1. Open the project folder in Visual Studio Code.
2. Open the integrated terminal.
3. Run the following command:

```bash id="9k5vqp"
python main.py
```

---

## Sample Menu

```text id="ck2mfw"
========== Hospital Patient Record System ==========
1. Add Patient
2. Display Patients
3. Search Patient
4. Update Patient
5. Delete Patient
6. Save Records
7. Exit
```

---

## Sample CSV Format

```csv id="4ynw7d"
Patient ID,Name,Disease,Age
P101,Anahita Singh,Fever,20
P102,Rahul Kumar,Diabetes,45
P103,Priya Sharma,Asthma,32
```

---

## Learning Outcomes

This project demonstrates practical implementation of:

* Object-Oriented Programming (OOP)
* Encapsulation
* Inheritance
* Abstraction
* Hospital Record Management
* CRUD (Create, Read, Update, Delete) Operations
* File Handling with CSV
* Exception Handling
* Menu-Driven Console Application Development

---

## Future Enhancements

* Doctor Management
* Appointment Scheduling
* Billing System
* Medicine Inventory
* Patient Discharge Summary
* Database Integration (SQLite/MySQL)
* User Authentication
* Graphical User Interface (GUI)

---

## Author

**Ava Acharya**
B.Tech Computer Science & Engineering Student
