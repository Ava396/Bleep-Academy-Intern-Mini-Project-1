from mcq_question import MCQQuestion
from quiz_manager import QuizManager
from file_handler import FileHandler


def main():

    manager = QuizManager()

    manager.questions = FileHandler.load_questions()

    while True:

        print("\n===== Quiz Management System =====")
        print("1. Add Question")
        print("2. Display Questions")
        print("3. Start Quiz")
        print("4. Save Questions")
        print("5. Exit")

        try:

            choice = int(input("Enter Choice: "))

            if choice == 1:

                question = MCQQuestion(
                    input("Question ID: "),
                    input("Question: "),
                    input("Option A: "),
                    input("Option B: "),
                    input("Option C: "),
                    input("Option D: "),
                    input("Correct Answer (A/B/C/D): ")
                )

                manager.add_question(question)

            elif choice == 2:

                manager.display_questions()

            elif choice == 3:

                manager.start_quiz()

            elif choice == 4:

                FileHandler.save_questions(
                    manager.questions
                )

            elif choice == 5:

                FileHandler.save_questions(
                    manager.questions
                )

                print("Thank you!")
                break

            else:

                print("Invalid Choice.")

        except ValueError:

            print("Invalid Input.")

        except Exception as e:

            print("Error:", e)


if __name__ == "__main__":
    main()