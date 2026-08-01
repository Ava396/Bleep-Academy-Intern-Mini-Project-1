import csv
import os
from online_course import OnlineCourse


class FileHandler:

    FILE_NAME = "courses.csv"

    @staticmethod
    def save_courses(courses):

        try:
            with open(FileHandler.FILE_NAME, "w", newline="", encoding="utf-8") as file:

                writer = csv.writer(file)

                writer.writerow([
                    "Course ID",
                    "Course Name",
                    "Instructor",
                    "Duration"
                ])

                for course in courses:

                    writer.writerow([
                        course.get_course_id(),
                        course.get_course_name(),
                        course.get_instructor(),
                        course.get_duration()
                    ])

            print("Courses saved successfully!")

        except Exception as e:
            print("Error:", e)

    @staticmethod
    def load_courses():

        courses = []

        if not os.path.exists(FileHandler.FILE_NAME):
            return courses

        try:
            with open(FileHandler.FILE_NAME, "r", encoding="utf-8") as file:

                reader = csv.reader(file)

                next(reader, None)

                for row in reader:

                    if len(row) != 4:
                        continue

                    courses.append(
                        OnlineCourse(
                            row[0],
                            row[1],
                            row[2],
                            row[3]
                        )
                    )

        except Exception as e:
            print("Error:", e)

        return courses