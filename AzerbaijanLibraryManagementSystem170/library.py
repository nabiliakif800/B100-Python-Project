"""Library service for the Azerbaijan Library Management System."""


from pathlib import Path

from book import Book
from member import Member
from storage import Storage


class Library:
    """Manage books, members, loans, and persistent CSV storage."""

    def __init__(self, books_file="books.csv", members_file="members.csv",
                 loans_file="loans.csv"):
        self.books_file = Path(books_file)
        self.members_file = Path(members_file)
        self.loans_file = Path(loans_file)
        self.storage = Storage()
        self.books = {}
        self.members = {}
        self.loans = {}
        self.load_data()

    def load_data(self):
        """Load books, members, and active loans from CSV files."""
        for row in self.storage.read_records(self.books_file):
            book = Book(
                row["book_id"], row["title"], row["author"],
                row.get("available", "True").lower() == "true"
            )
            self.books[book.book_id] = book

        for row in self.storage.read_records(self.members_file):
            member = Member(row["member_id"], row["name"], row["email"])
            self.members[member.member_id] = member

        for row in self.storage.read_records(self.loans_file):
            self.loans[row["book_id"]] = row["member_id"]

    def save_data(self):
        """Save all current records to CSV files through Storage."""
        self.storage.write_records(
            self.books_file,
            ["book_id", "title", "author", "available"],
            [book.to_dict() for book in self.books.values()],
        )
        self.storage.write_records(
            self.members_file,
            ["member_id", "name", "email"],
            [member.to_dict() for member in self.members.values()],
        )
        self.storage.write_records(
            self.loans_file,
            ["book_id", "member_id"],
            [{"book_id": book_id, "member_id": member_id}
             for book_id, member_id in self.loans.items()],
        )

    def add_book(self, book):
        """Add a book with a unique ID to the catalogue."""
        if book.book_id in self.books:
            raise ValueError("A book with this ID already exists.")
        self.books[book.book_id] = book
        self.save_data()

    def remove_book(self, book_id):
        """Remove an available book from the catalogue."""
        book_id = str(book_id)
        if book_id not in self.books:
            raise ValueError("Book not found.")
        if not self.books[book_id].available:
            raise ValueError("A borrowed book cannot be removed.")
        del self.books[book_id]
        self.save_data()

    def register_member(self, member):
        """Register a member with a unique member ID."""
        if member.member_id in self.members:
            raise ValueError("A member with this ID already exists.")
        self.members[member.member_id] = member
        self.save_data()

    def search_books(self, search_term):
        """Search book titles and authors without case sensitivity."""
        term = search_term.strip().casefold()
        return [
            book for book in self.books.values()
            if term in book.title.casefold()
            or term in book.author.casefold()
        ]

    def borrow_book(self, book_id, member_id):
        """Create a loan if the book and member exist."""
        book_id, member_id = str(book_id), str(member_id)
        if book_id not in self.books:
            raise ValueError("Book not found.")
        if member_id not in self.members:
            raise ValueError("Member not found.")
        self.books[book_id].borrow()
        self.loans[book_id] = member_id
        self.save_data()

    def return_book(self, book_id):
        """Close an active loan and make the book available."""
        book_id = str(book_id)
        if book_id not in self.loans:
            raise ValueError("No active loan exists for this book.")
        self.books[book_id].return_book()
        del self.loans[book_id]
        self.save_data()

    def list_borrowed_books(self):
        """Return borrowed books together with their members."""
        borrowed = []
        for book_id, member_id in self.loans.items():
            book = self.books.get(book_id)
            member = self.members.get(member_id)
            if book is not None and member is not None:
                borrowed.append((book, member))
        return borrowed

    def list_available_books(self):
        """Return all books that can currently be borrowed."""
        return [book for book in self.books.values() if book.available]
