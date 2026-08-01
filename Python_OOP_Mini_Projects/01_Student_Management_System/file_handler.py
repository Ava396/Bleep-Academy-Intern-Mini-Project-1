import csv
import os
from student import Student


class FileHandler:
    FILE_NAME = "students.csv"

    @staticmethod
    def save_students(students):
        try:
            with open(FileHandler.FILE_NAME, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)

                # Header
                writer.writerow(["Student ID", "Name", "Marks"])

                # Student Records
                for student in students:
                    writer.writerow([
                        student.get_student_id(),
                        student.get_name(),
                        student.get_marks()
                    ])

            print("✅ Records saved successfully!")

        except Exception as e:
            print("Error saving file:", e)

    @staticmethod
    def load_students():
        students = []

        # If file doesn't exist, return an empty list
        if not os.path.exists(FileHandler.FILE_NAME):
            return students

        try:
            with open(FileHandler.FILE_NAME, "r", newline="", encoding="utf-8") as file:
                reader = csv.reader(file)

                # Skip header safely
                next(reader, None)

                for row in reader:
                    # Skip empty or invalid rows
                    if len(row) != 3:
                        continue

                    student = Student(
                        row[0],
                        row[1],
                        float(row[2])
                    )

                    students.append(student)

        except Exception as e:
            print("Error loading file:", e)

        return students