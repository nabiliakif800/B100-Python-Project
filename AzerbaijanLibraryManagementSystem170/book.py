"""Book model for the Azerbaijan Library Management System."""


class Book:
    """Represent a book held by the Azerbaijan library."""

    def __init__(self, book_id, title, author, available=True):
        self.book_id = str(book_id).strip()
        self.title = title.strip()
        self.author = author.strip()
        self.available = bool(available)

    def borrow(self):
        """Mark this book as borrowed."""
        if not self.available:
            raise ValueError("This book is already borrowed.")
        self.available = False

    def return_book(self):
        """Mark this book as available."""
        if self.available:
            raise ValueError("This book is already available.")
        self.available = True

    def update_details(self, title=None, author=None):
        """Update the title and/or author."""
        if title is not None and title.strip():
            self.title = title.strip()
        if author is not None and author.strip():
            self.author = author.strip()

    def display_details(self):
        """Return a readable description of the book."""
        status = "Available" if self.available else "Borrowed"
        return f"{self.book_id} | {self.title} | {self.author} | {status}"

    def to_dict(self):
        """Convert the book to a CSV-friendly dictionary."""
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "available": str(self.available),
        }
