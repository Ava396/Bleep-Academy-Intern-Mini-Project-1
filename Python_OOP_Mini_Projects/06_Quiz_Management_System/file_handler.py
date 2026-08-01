import csv
import os
from mcq_question import MCQQuestion


class FileHandler:

    FILE_NAME = "questions.csv"

    @staticmethod
    def save_questions(questions):

        try:

            with open(FileHandler.FILE_NAME, "w", newline="", encoding="utf-8") as file:

                writer = csv.writer(file)

                writer.writerow([
                    "ID",
                    "Question",
                    "Option1",
                    "Option2",
                    "Option3",
                    "Option4",
                    "Answer"
                ])

                for q in questions:

                    writer.writerow([
                        q.get_question_id(),
                        q.get_question_text(),
                        q._MCQQuestion__option1,
                        q._MCQQuestion__option2,
                        q._MCQQuestion__option3,
                        q._MCQQuestion__option4,
                        q.get_answer()
                    ])

            print("Questions saved successfully!")

        except Exception as e:

            print("Error:", e)

    @staticmethod
    def load_questions():

        questions = []

        if not os.path.exists(FileHandler.FILE_NAME):
            return questions

        try:

            with open(FileHandler.FILE_NAME, "r", encoding="utf-8") as file:

                reader = csv.reader(file)

                next(reader, None)

                for row in reader:

                    if len(row) != 7:
                        continue

                    questions.append(

                        MCQQuestion(
                            row[0],
                            row[1],
                            row[2],
                            row[3],
                            row[4],
                            row[5],
                            row[6]
                        )
                    )

        except Exception as e:

            print("Error:", e)

        return questions