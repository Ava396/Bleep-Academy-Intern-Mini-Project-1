from employee import Employee


class FullTimeEmployee(Employee):

    def __init__(self, emp_id, name, basic_salary):
        super().__init__(emp_id, name)
        self.__basic_salary = float(basic_salary)

    def get_basic_salary(self):
        return self.__basic_salary

    def set_basic_salary(self, salary):
        self.__basic_salary = float(salary)

    def calculate_salary(self):
        hra = self.__basic_salary * 0.20
        da = self.__basic_salary * 0.10
        return self.__basic_salary + hra + da

    def display_details(self):
        print("-" * 45)
        print(f"Employee ID : {self.get_emp_id()}")
        print(f"Name        : {self.get_name()}")
        print(f"Basic Salary: ₹{self.__basic_salary:.2f}")
        print(f"Net Salary  : ₹{self.calculate_salary():.2f}")
        print("-" * 45)