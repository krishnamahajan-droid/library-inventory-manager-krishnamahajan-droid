# inventory.py

import json
from pathlib import Path
from book import Book

FILE_PATH = Path("books.json")

class LibraryInventory:
    def __init__(self):
        # start with an empty list; we'll load saved books next if any
        self.books = []

    def add_book(self, book):
        # do not add duplicate ISBNs
        if self.search_by_isbn(book.isbn) is None:
            self.books.append(book)
            return True
        return False

    def search_by_title(self, title):
        # return first book with title containing the search text (case-insensitive)
        for b in self.books:
            if title.lower() in b.title.lower():
                return b
        return None

    def search_by_isbn(self, isbn):
        for b in self.books:
            if b.isbn == isbn:
                return b
        return None

    def display_all(self):
        if not self.books:
            print("No books in inventory.")
        for b in self.books:
            print(b)

    def save_to_file(self):
        data = [b.to_dict() for b in self.books]
        with open(FILE_PATH, "w") as f:
            json.dump(data, f, indent=2)

    def load_from_file(self):
        if FILE_PATH.exists():
            try:
                with open(FILE_PATH, "r") as f:
                    data = json.load(f)
                    self.books = [Book(item["title"], item["author"], item["isbn"], item.get("status", "available")) for item in data]
            except Exception:
                print("Could not read books.json (it may be corrupted). Starting with empty inventory.")
                self.books = []
