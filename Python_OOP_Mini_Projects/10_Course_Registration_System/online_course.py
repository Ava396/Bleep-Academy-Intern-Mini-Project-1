from course import Course


class OnlineCourse(Course):

    def __init__(self, course_id, course_name, instructor, duration):
        super().__init__(course_id, course_name)
        self.__instructor = instructor
        self.__duration = duration

    def get_instructor(self):
        return self.__instructor

    def get_duration(self):
        return self.__duration

    def set_instructor(self, instructor):
        self.__instructor = instructor

    def set_duration(self, duration):
        self.__duration = duration

    def display_details(self):
        print("-" * 45)
        print(f"Course ID  : {self.get_course_id()}")
        print(f"Course     : {self.get_course_name()}")
        print(f"Instructor : {self.__instructor}")
        print(f"Duration   : {self.__duration}")
        print("-" * 45)