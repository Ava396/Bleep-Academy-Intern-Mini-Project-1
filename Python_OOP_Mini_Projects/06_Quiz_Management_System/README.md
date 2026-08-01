# Quiz Management System

## Project Description

The **Quiz Management System** is a console-based Python application developed using **Object-Oriented Programming (OOP)** principles. It allows users to create, manage, and attempt multiple-choice quizzes. The application supports adding questions, displaying quizzes, conducting quiz sessions, calculating scores, and storing quiz data in CSV format for persistent storage.

---

## Features

* Add New Quiz Questions
* Display All Questions
* Start Quiz
* Calculate Quiz Score
* Save Quiz Records to CSV
* Load Quiz Records from CSV
* Input Validation and Exception Handling

---

## OOP Concepts Used

### 1. Classes & Objects

* Question
* MCQQuestion
* QuizManager
* FileHandler

### 2. Encapsulation

* Question details are protected using private/protected attributes.
* Getter and setter methods provide controlled access to question data.

### 3. Inheritance

* `MCQQuestion` inherits from the abstract `Question` class.

### 4. Abstraction

* Implemented using Python's `ABC` (Abstract Base Class) module.
* The `Question` class defines the common structure for quiz questions.

### 5. File Handling

* Quiz questions are stored and retrieved using the `questions.csv` file.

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

```text id="bn7k6w"
06_Quiz_Management_System
│
├── main.py
├── question.py
├── mcq_question.py
├── quiz_manager.py
├── file_handler.py
├── questions.csv
├── README.md
└── screenshots/
```

---

## How to Run

1. Open the project folder in Visual Studio Code.
2. Open the integrated terminal.
3. Run the following command:

```bash id="r6n5tp"
python main.py
```

---

## Sample Menu

```text id="g8k2zm"
========== Quiz Management System ==========
1. Add Question
2. Display Questions
3. Start Quiz
4. Save Records
5. Exit
```

---

## Sample CSV Format

```csv id="m4x9qh"
ID,Question,Option1,Option2,Option3,Option4,Answer
Q101,What is the capital of India?,Delhi,Mumbai,Chennai,Kolkata,Delhi
Q102,Which language is used for AI?,Python,C,HTML,CSS,Python
```

---

## Learning Outcomes

This project demonstrates practical implementation of:

* Object-Oriented Programming (OOP)
* Encapsulation
* Inheritance
* Abstraction
* Quiz Management
* File Handling with CSV
* Exception Handling
* Menu-Driven Console Application Development

---

## Future Enhancements

* Timer-Based Quiz
* Multiple Quiz Categories
* Leaderboard and High Scores
* Random Question Generation
* Difficulty Levels
* Database Integration (SQLite/MySQL)
* User Authentication
* Graphical User Interface (GUI)

---

## Author

**Ava Acharya**
B.Tech Computer Science & Engineering Student
