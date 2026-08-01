from person import Person


class Student(Person):
    def __init__(self, student_id, name, marks):
        super().__init__(student_id, name)
        self.__marks = marks

    # Getter
    def get_marks(self):
        return self.__marks

    # Setter
    def set_marks(self, marks):
        self.__marks = marks

    def display_details(self):
        print(
            f"ID: {self.get_student_id()} | "
            f"Name: {self.get_name()} | "
            f"Marks: {self.__marks}"
        )