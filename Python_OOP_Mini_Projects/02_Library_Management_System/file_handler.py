import csv
import os
from book import Book


class FileHandler:

    FILE_NAME = "books.csv"

    @staticmethod
    def save_books(books):
        try:
            with open(FileHandler.FILE_NAME, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)

                # Header
                writer.writerow(["Book ID", "Title", "Author", "Available"])

                # Data
                for book in books:
                    writer.writerow([
                        book.get_book_id(),
                        book.get_title(),
                        book.get_author(),
                        book.is_available()
                    ])

            print("✅ Records saved successfully!")

        except Exception as e:
            print("Error saving file:", e)

    @staticmethod
    def load_books():
        books = []

        if not os.path.exists(FileHandler.FILE_NAME):
            return books

        try:
            with open(FileHandler.FILE_NAME, "r", newline="", encoding="utf-8") as file:
                reader = csv.reader(file)

                # Skip Header
                next(reader, None)

                for row in reader:

                    if len(row) != 4:
                        continue

                    available = row[3] == "True"

                    book = Book(
                        row[0],
                        row[1],
                        row[2],
                        available
                    )

                    books.append(book)

        except Exception as e:
            print("Error loading file:", e)

        return books