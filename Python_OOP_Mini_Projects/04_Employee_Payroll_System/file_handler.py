import csv
import os
from full_time_employee import FullTimeEmployee


class FileHandler:

    FILE_NAME = "employees.csv"

    @staticmethod
    def save_employees(employees):

        try:
            with open(FileHandler.FILE_NAME, "w", newline="", encoding="utf-8") as file:

                writer = csv.writer(file)

                writer.writerow([
                    "Employee ID",
                    "Name",
                    "Basic Salary"
                ])

                for employee in employees:

                    writer.writerow([
                        employee.get_emp_id(),
                        employee.get_name(),
                        employee.get_basic_salary()
                    ])

            print("✅ Employee records saved successfully!")

        except Exception as e:

            print("Error saving file:", e)

    @staticmethod
    def load_employees():

        employees = []

        if not os.path.exists(FileHandler.FILE_NAME):
            return employees

        try:

            with open(FileHandler.FILE_NAME, "r", newline="", encoding="utf-8") as file:

                reader = csv.reader(file)

                next(reader, None)

                for row in reader:

                    if len(row) != 3:
                        continue

                    employee = FullTimeEmployee(
                        row[0],
                        row[1],
                        float(row[2])
                    )

                    employees.append(employee)

        except Exception as e:

            print("Error loading file:", e)

        return employees