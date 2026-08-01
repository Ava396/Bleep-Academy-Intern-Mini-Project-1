from online_course import OnlineCourse
from course_manager import CourseManager
from file_handler import FileHandler


def main():

    manager = CourseManager()
    manager.courses = FileHandler.load_courses()

    while True:

        print("\n===== Course Registration System =====")
        print("1. Add Course")
        print("2. Display Courses")
        print("3. Search Course")
        print("4. Update Course")
        print("5. Delete Course")
        print("6. Save Records")
        print("7. Exit")

        try:

            choice = int(input("Enter Choice: "))

            if choice == 1:

                course = OnlineCourse(
                    input("Course ID: "),
                    input("Course Name: "),
                    input("Instructor: "),
                    input("Duration: ")
                )

                manager.add_course(course)

            elif choice == 2:

                manager.display_courses()

            elif choice == 3:

                course = manager.search_course(
                    input("Course ID: ")
                )

                if course:
                    course.display_details()
                else:
                    print("Course not found.")

            elif choice == 4:

                manager.update_course(
                    input("Course ID: "),
                    input("New Course Name: "),
                    input("New Instructor: "),
                    input("New Duration: ")
                )

            elif choice == 5:

                manager.delete_course(
                    input("Course ID: ")
                )

            elif choice == 6:

                FileHandler.save_courses(
                    manager.courses
                )

            elif choice == 7:

                FileHandler.save_courses(
                    manager.courses
                )
                print("Thank you!")
                break

            else:
                print("Invalid choice.")

        except ValueError:
            print("Invalid input.")

        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    main()