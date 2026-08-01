from student import Student


class StudentManager:
    def __init__(self):
        self.students = []

    # Add Student
    def add_student(self, student):
        self.students.append(student)
        print("✅ Student added successfully!")

    # Display Students
    def display_students(self):
        if not self.students:
            print("No student records found.")
            return

        print("\n----- Student Records -----")
        for student in self.students:
            student.display_details()

    # Search Student
    def search_student(self, student_id):
        for student in self.students:
            if student.get_student_id() == student_id:
                return student
        return None

    # Update Student
    def update_student(self, student_id, new_name, new_marks):
        student = self.search_student(student_id)

        if student:
            student.set_name(new_name)
            student.set_marks(new_marks)
            print("✅ Student updated successfully!")
        else:
            print("❌ Student not found.")

    # Delete Student
    def delete_student(self, student_id):
        student = self.search_student(student_id)

        if student:
            self.students.remove(student)
            print("✅ Student deleted successfully!")
        else:
            print("❌ Student not found.")

    # Calculate Average Marks
    def calculate_average(self):
        if not self.students:
            return 0

        total = sum(student.get_marks() for student in self.students)
        return total / len(self.students)