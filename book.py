# book.py

class Book:
    def __init__(self, title, author, isbn, status="available"):
        # store values given when creating a book
        self.title = title
        self.author = author
        self.isbn = isbn
        self.status = status

    def issue(self):
        # change status to 'issued' only if it was 'available'
        if self.status == "available":
            self.status = "issued"
            return True
        return False

    def return_book(self):
        # change status back to available
        self.status = "available"

    def is_available(self):
        # tells if book is available
        return self.status == "available"

    def to_dict(self):
        # convert book to a dictionary (useful for saving to JSON)
        return {
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "status": self.status
        }

    def __str__(self):
        # how the book will look when we print it
        return f"{self.title} | {self.author} | ISBN:{self.isbn} | {self.status}"
