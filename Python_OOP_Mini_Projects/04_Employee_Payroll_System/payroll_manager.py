from full_time_employee import FullTimeEmployee


class PayrollManager:

    def __init__(self):
        self.employees = []

    def add_employee(self, employee):
        if self.search_employee(employee.get_emp_id()):
            print("Employee ID already exists.")
            return

        self.employees.append(employee)
        print("Employee added successfully!")

    def search_employee(self, emp_id):
        for employee in self.employees:
            if employee.get_emp_id() == emp_id:
                return employee
        return None

    def display_employees(self):
        if not self.employees:
            print("No employee records found.")
            return

        for employee in self.employees:
            employee.display_details()

    def calculate_salary(self, emp_id):
        employee = self.search_employee(emp_id)

        if employee:
            print(f"Net Salary: ₹{employee.calculate_salary():.2f}")
        else:
            print("Employee not found.")

    def generate_payslip(self, emp_id):
        employee = self.search_employee(emp_id)

        if employee:
            basic = employee.get_basic_salary()
            hra = basic * 0.20
            da = basic * 0.10
            net = employee.calculate_salary()

            print("\n========== PAYSLIP ==========")
            print(f"Employee ID : {employee.get_emp_id()}")
            print(f"Employee Name : {employee.get_name()}")
            print(f"Basic Salary : ₹{basic:.2f}")
            print(f"HRA (20%) : ₹{hra:.2f}")
            print(f"DA (10%) : ₹{da:.2f}")
            print("-----------------------------")
            print(f"Net Salary : ₹{net:.2f}")
            print("=============================")

        else:
            print("Employee not found.")

    def update_employee(self, emp_id, name, salary):
        employee = self.search_employee(emp_id)

        if employee:
            employee.set_name(name)
            employee.set_basic_salary(salary)
            print("Employee updated successfully!")
        else:
            print("Employee not found.")

    def delete_employee(self, emp_id):
        employee = self.search_employee(emp_id)

        if employee:
            self.employees.remove(employee)
            print("Employee deleted successfully!")
        else:
            print("Employee not found.")