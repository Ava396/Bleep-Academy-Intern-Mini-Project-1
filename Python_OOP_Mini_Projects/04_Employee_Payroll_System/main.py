from full_time_employee import FullTimeEmployee
from payroll_manager import PayrollManager
from file_handler import FileHandler


def main():

    manager = PayrollManager()

    manager.employees = FileHandler.load_employees()

    while True:

        print("\n========== Employee Payroll System ==========")
        print("1. Add Employee")
        print("2. Display Employees")
        print("3. Search Employee")
        print("4. Calculate Salary")
        print("5. Generate Payslip")
        print("6. Save Records")
        print("7. Exit")

        try:

            choice = int(input("\nEnter your choice: "))

            if choice == 1:

                emp_id = input("Employee ID: ")
                name = input("Employee Name: ")
                salary = float(input("Basic Salary: "))

                employee = FullTimeEmployee(emp_id, name, salary)

                manager.add_employee(employee)

            elif choice == 2:

                manager.display_employees()

            elif choice == 3:

                emp_id = input("Employee ID: ")

                employee = manager.search_employee(emp_id)

                if employee:
                    employee.display_details()
                else:
                    print("❌ Employee not found.")

            elif choice == 4:

                manager.calculate_salary(
                    input("Employee ID: ")
                )

            elif choice == 5:

                manager.generate_payslip(
                    input("Employee ID: ")
                )

            elif choice == 6:

                FileHandler.save_employees(
                    manager.employees
                )

            elif choice == 7:

                FileHandler.save_employees(
                    manager.employees
                )

                print("👋 Thank you!")
                break

            else:

                print("❌ Invalid choice.")

        except ValueError:

            print("❌ Invalid input.")

        except Exception as e:

            print("Error:", e)


if __name__ == "__main__":
    main()