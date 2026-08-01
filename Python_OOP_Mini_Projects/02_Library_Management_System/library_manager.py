from book import Book


class LibraryManager:

    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print("✅ Book added successfully!")

    def display_books(self):
        if not self.books:
            print("No books available.")
            return

        for book in self.books:
            book.display_details()

    def search_book(self, book_id):
        for book in self.books:
            if book.get_book_id() == book_id:
                return book
        return None

    def issue_book(self, book_id):
        book = self.search_book(book_id)

        if book:
            if book.is_available():
                book.set_available(False)
                print("✅ Book issued successfully!")
            else:
                print("❌ Book is already issued.")
        else:
            print("❌ Book not found.")

    def return_book(self, book_id):
        book = self.search_book(book_id)

        if book:
            if not book.is_available():
                book.set_available(True)
                print("✅ Book returned successfully!")
            else:
                print("Book is already available.")
        else:
            print("❌ Book not found.")

    def delete_book(self, book_id):
        book = self.search_book(book_id)

        if book:
            self.books.remove(book)
            print("✅ Book deleted successfully!")
        else:
            print("❌ Book not found.")