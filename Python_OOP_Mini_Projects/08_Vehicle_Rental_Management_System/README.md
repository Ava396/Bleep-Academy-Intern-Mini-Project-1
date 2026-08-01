# Vehicle Rental Management System

## Project Description

The **Vehicle Rental Management System** is a console-based Python application developed using **Object-Oriented Programming (OOP)** principles. It enables users to manage vehicle rental operations efficiently by adding vehicles, searching records, renting and returning vehicles, and maintaining rental information. The application stores vehicle data in CSV format for persistent storage across program executions.

---

## Features

* Add New Vehicle
* Display All Vehicles
* Search Vehicle by Vehicle ID
* Rent Vehicle
* Return Vehicle
* Delete Vehicle Record
* Save Vehicle Records to CSV
* Load Vehicle Records from CSV
* Input Validation and Exception Handling

---

## OOP Concepts Used

### 1. Classes & Objects

* Vehicle
* Car
* RentalManager
* FileHandler

### 2. Encapsulation

* Vehicle details are protected using private/protected attributes.
* Getter and setter methods provide controlled access to vehicle information.

### 3. Inheritance

* `Car` inherits from the abstract `Vehicle` class.

### 4. Abstraction

* Implemented using Python's `ABC` (Abstract Base Class) module.
* The `Vehicle` class defines the common structure for rental vehicles.

### 5. File Handling

* Vehicle records are stored and retrieved using the `vehicles.csv` file.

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

```text id="3uw7kg"
08_Vehicle_Rental_Management_System
│
├── main.py
├── vehicle.py
├── car.py
├── rental_manager.py
├── file_handler.py
├── vehicles.csv
├── README.md
└── screenshots/
```

---

## How to Run

1. Open the project folder in Visual Studio Code.
2. Open the integrated terminal.
3. Run the following command:

```bash id="h7s2qk"
python main.py
```

---

## Sample Menu

```text id="1hw6zt"
========== Vehicle Rental Management System ==========
1. Add Vehicle
2. Display Vehicles
3. Search Vehicle
4. Rent Vehicle
5. Return Vehicle
6. Delete Vehicle
7. Save Records
8. Exit
```

---

## Sample CSV Format

```csv id="b0n2vr"
Vehicle ID,Brand,Model,Rent Per Day
V101,Toyota,Corolla,2000
V102,Hyundai,Creta,2500
V103,Honda,City,2200
```

---

## Learning Outcomes

This project demonstrates practical implementation of:

* Object-Oriented Programming (OOP)
* Encapsulation
* Inheritance
* Abstraction
* Vehicle Rental Management
* CRUD (Create, Read, Update, Delete) Operations
* File Handling with CSV
* Exception Handling
* Menu-Driven Console Application Development

---

## Future Enhancements

* Customer Management
* Rental History
* Online Booking System
* Vehicle Availability Tracking
* Payment Integration
* Database Integration (SQLite/MySQL)
* User Authentication
* Graphical User Interface (GUI)

---

## Author

**Ava Acharya**
B.Tech Computer Science & Engineering Student
