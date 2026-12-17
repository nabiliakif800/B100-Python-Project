"""Librarian model for the Azerbaijan Library Management System."""


class Librarian:
    """Represent a librarian who performs administrative actions."""

    def __init__(self, staff_id, name):
        self.staff_id = str(staff_id).strip()
        self.name = name.strip()

    def add_book(self, library, book):
        """Add a book through the library service."""
        return library.add_book(book)

    def remove_book(self, library, book_id):
        """Remove a book through the library service."""
        return library.remove_book(book_id)

    def register_member(self, library, member):
        """Register a member through the library service."""
        return library.register_member(member)

    def list_borrowed_books(self, library):
        """Return all currently borrowed books."""
        return library.list_borrowed_books()
