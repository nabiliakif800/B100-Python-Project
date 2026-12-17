"""Command-line application for the Azerbaijan Library Management System."""


from book import Book
from member import Member
from librarian import Librarian
from library import Library


def show_menu():
    """Display the main menu."""
    print("\n=== AZERBAIJAN LIBRARY MANAGEMENT SYSTEM ===")
    print("1. List all books")
    print("2. Add a book")
    print("3. Search books")
    print("4. Register a member")
    print("5. Borrow a book")
    print("6. Return a book")
    print("7. List borrowed books")
    print("8. Exit")


def list_books(library):
    """Display every book in the catalogue."""
    if not library.books:
        print("The catalogue is empty.")
        return
    for book in library.books.values():
        print(book.display_details())


def main():
    """Run the interactive library application."""
    library = Library()
    librarian = Librarian("STAFF001", "Library Administrator")

    # Load Azerbaijani and international books on the first run.
    if not library.books:
        sample_books = [
            Book("AZ001", "Ali and Nino", "Kurban Said"),
            Book("AZ002", "The Book of Dede Korkut", "Anonymous"),
            Book("AZ003", "Leyli and Majnun", "Nizami Ganjavi"),
            Book("AZ004", "The Dead", "Jalil Mammadguluzadeh"),
            Book("INT001", "Pride and Prejudice", "Jane Austen"),
            Book("INT002", "1984", "George Orwell"),
            Book("INT003", "The Little Prince", "Antoine de Saint-Exupery"),
            Book("INT004", "The Hobbit", "J. R. R. Tolkien"),
        ]
        for book in sample_books:
            librarian.add_book(library, book)

    if not library.members:
        librarian.register_member(
            library,
            Member("MEM001", "Sample Library Member", "member@example.com")
        )

    while True:
        show_menu()
        choice = input("Choose an option (1-8): ").strip()

        try:
            if choice == "1":
                list_books(library)
            elif choice == "2":
                book = Book(
                    input("Book ID: "),
                    input("Book title: "),
                    input("Author: "),
                )
                librarian.add_book(library, book)
                print("Book added successfully.")
            elif choice == "3":
                term = input("Enter a title or author: ")
                results = library.search_books(term)
                if results:
                    for book in results:
                        print(book.display_details())
                else:
                    print("No matching books were found.")
            elif choice == "4":
                member = Member(
                    input("Member ID: "),
                    input("Full name: "),
                    input("Email address: "),
                )
                librarian.register_member(library, member)
                print("Member registered successfully.")
            elif choice == "5":
                library.borrow_book(
                    input("Book ID: "), input("Member ID: ")
                )
                print("Book borrowed successfully.")
            elif choice == "6":
                library.return_book(input("Book ID: "))
                print("Book returned successfully.")
            elif choice == "7":
                borrowed = librarian.list_borrowed_books(library)
                if not borrowed:
                    print("There are no borrowed books.")
                for book, member in borrowed:
                    print(f"{book.title} — borrowed by {member.name}")
            elif choice == "8":
                library.save_data()
                print("All data has been saved. Goodbye!")
                break
            else:
                print("Invalid choice. Select a number from 1 to 8.")
        except (ValueError, RuntimeError) as error:
            print(f"Error: {error}")
        except (EOFError, KeyboardInterrupt):
            print("\nApplication interrupted. Saving data...")
            library.save_data()
            break


if __name__ == "__main__":
    main()
