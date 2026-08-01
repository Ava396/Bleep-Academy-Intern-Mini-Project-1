from online_course import OnlineCourse


class CourseManager:

    def __init__(self):
        self.courses = []

    def add_course(self, course):

        if self.search_course(course.get_course_id()):
            print("Course ID already exists.")
            return

        self.courses.append(course)
        print("Course added successfully!")

    def search_course(self, course_id):

        for course in self.courses:
            if course.get_course_id() == course_id:
                return course

        return None

    def display_courses(self):

        if not self.courses:
            print("No courses available.")
            return

        for course in self.courses:
            course.display_details()

    def update_course(self, course_id, name, instructor, duration):

        course = self.search_course(course_id)

        if course:
            course.set_course_name(name)
            course.set_instructor(instructor)
            course.set_duration(duration)
            print("Course updated successfully!")
        else:
            print("Course not found.")

    def delete_course(self, course_id):

        course = self.search_course(course_id)

        if course:
            self.courses.remove(course)
            print("Course deleted successfully!")
        else:
            print("Course not found.")