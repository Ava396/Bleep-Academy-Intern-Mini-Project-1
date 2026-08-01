# Inventory Management System

## Project Description

The **Inventory Management System** is a console-based Python application developed using **Object-Oriented Programming (OOP)** principles. It helps users efficiently manage product inventory by adding, searching, updating, deleting, and displaying product records. The application stores inventory data in CSV format, ensuring persistent storage and easy record management.

---

## Features

* Add New Product
* Display All Products
* Search Product by Product ID
* Update Product Details
* Delete Product
* Manage Product Quantity
* Save Inventory Records to CSV
* Load Inventory Records from CSV
* Input Validation and Exception Handling

---

## OOP Concepts Used

### 1. Classes & Objects

* Product
* ElectronicProduct
* InventoryManager
* FileHandler

### 2. Encapsulation

* Product details are protected using private/protected attributes.
* Getter and setter methods provide controlled access to product information.

### 3. Inheritance

* `ElectronicProduct` inherits from the abstract `Product` class.

### 4. Abstraction

* Implemented using Python's `ABC` (Abstract Base Class) module.
* The `Product` class defines the common structure for inventory items.

### 5. File Handling

* Inventory records are stored and retrieved using the `products.csv` file.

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
05_Inventory_Management_System
│
├── main.py
├── product.py
├── electronic_product.py
├── inventory_manager.py
├── file_handler.py
├── products.csv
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
========== Inventory Management System ==========
1. Add Product
2. Display Products
3. Search Product
4. Update Product
5. Delete Product
6. Save Records
7. Exit
```

---

## Sample CSV Format

```csv
Product ID,Product Name,Price,Quantity
P101,Laptop,65000,10
P102,Keyboard,1200,25
P103,Mouse,800,40
```

---

## Learning Outcomes

This project demonstrates practical implementation of:

* Object-Oriented Programming (OOP)
* Encapsulation
* Inheritance
* Abstraction
* Inventory Management
* CRUD (Create, Read, Update, Delete) Operations
* File Handling with CSV
* Exception Handling
* Menu-Driven Console Application Development

---

## Future Enhancements

* Barcode Integration
* Low Stock Alerts
* Product Categories
* Supplier Management
* Sales Reporting
* Database Integration (SQLite/MySQL)
* User Authentication
* Graphical User Interface (GUI)

---

## Author

**Ava Acharya**
B.Tech Computer Science & Engineering Student
