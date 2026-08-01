from book import Book
from library_manager import LibraryManager
from file_handler import FileHandler


def main():

    manager = LibraryManager()

    # Load Existing Books
    manager.books = FileHandler.load_books()

    while True:

        print("\n========== Library Management System ==========")
        print("1. Add Book")
        print("2. Display Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Delete Book")
        print("7. Save Records")
        print("8. Exit")

        try:

            choice = int(input("\nEnter your choice: "))

            if choice == 1:

                book_id = input("Book ID: ")
                title = input("Title: ")
                author = input("Author: ")

                manager.add_book(
                    Book(book_id, title, author)
                )

            elif choice == 2:

                manager.display_books()

            elif choice == 3:

                book = manager.search_book(
                    input("Enter Book ID: ")
                )

                if book:
                    book.display_details()
                else:
                    print("❌ Book not found.")

            elif choice == 4:

                manager.issue_book(
                    input("Enter Book ID: ")
                )

            elif choice == 5:

                manager.return_book(
                    input("Enter Book ID: ")
                )

            elif choice == 6:

                manager.delete_book(
                    input("Enter Book ID: ")
                )

            elif choice == 7:

                FileHandler.save_books(manager.books)

            elif choice == 8:

                FileHandler.save_books(manager.books)
                print("👋 Thank you!")
                break

            else:

                print("Invalid Choice.")

        except ValueError:

            print("Please enter a valid number.")

        except Exception as e:

            print("Error:", e)


if __name__ == "__main__":
    main()