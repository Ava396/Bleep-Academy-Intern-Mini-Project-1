from abc import ABC, abstractmethod


class LibraryItem(ABC):
    def __init__(self, book_id, title):
        self._book_id = book_id
        self._title = title

    # Getters
    def get_book_id(self):
        return self._book_id

    def get_title(self):
        return self._title

    # Setter
    def set_title(self, title):
        self._title = title

    @abstractmethod
    def display_details(self):
        pass