from student import Student
from student_manager import StudentManager
from file_handler import FileHandler


def main():
    manager = StudentManager()

    # Load existing students
    manager.students = FileHandler.load_students()

    while True:
        print("\n========== Student Management System ==========")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Calculate Average Marks")
        print("7. Save Records")
        print("8. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 1:
                student_id = input("Enter Student ID: ")
                name = input("Enter Student Name: ")
                marks = float(input("Enter Marks: "))

                student = Student(student_id, name, marks)
                manager.add_student(student)

            elif choice == 2:
                manager.display_students()

            elif choice == 3:
                student_id = input("Enter Student ID: ")
                student = manager.search_student(student_id)

                if student:
                    print("\nStudent Found:")
                    student.display_details()
                else:
                    print("❌ Student not found.")

            elif choice == 4:
                student_id = input("Enter Student ID: ")
                new_name = input("Enter New Name: ")
                new_marks = float(input("Enter New Marks: "))

                manager.update_student(student_id, new_name, new_marks)

            elif choice == 5:
                student_id = input("Enter Student ID: ")
                manager.delete_student(student_id)

            elif choice == 6:
                average = manager.calculate_average()
                print(f"\nAverage Marks = {average:.2f}")

            elif choice == 7:
                FileHandler.save_students(manager.students)

            elif choice == 8:
                FileHandler.save_students(manager.students)
                print("\n✅ Records saved successfully.")
                print("👋 Thank you for using Student Management System!")
                break

            else:
                print("❌ Invalid choice. Please enter 1-8.")

        except ValueError:
            print("❌ Invalid input! Please enter numeric values where required.")

        except Exception as e:
            print("An error occurred:", e)


if __name__ == "__main__":
    main()