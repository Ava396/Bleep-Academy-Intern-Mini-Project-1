from library_item import LibraryItem


class Book(LibraryItem):
    def __init__(self, book_id, title, author, available=True):
        super().__init__(book_id, title)
        self.__author = author
        self.__available = available

    # Getters
    def get_author(self):
        return self.__author

    def is_available(self):
        return self.__available

    # Setters
    def set_author(self, author):
        self.__author = author

    def set_available(self, available):
        self.__available = available

    def display_details(self):
        status = "Available" if self.__available else "Issued"

        print("-" * 45)
        print(f"Book ID : {self.get_book_id()}")
        print(f"Title   : {self.get_title()}")
        print(f"Author  : {self.__author}")
        print(f"Status  : {status}")
        print("-" * 45)