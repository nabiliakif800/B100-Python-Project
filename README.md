[README.md](https://github.com/user-attachments/files/36508469/README.md)
# Azerbaijan Library Management System

## Project Overview

Azerbaijan Library Management System is a command line library management system implemented using Python language to manage library books, members and transactions related to borrowing and returning books.

## Features

- List all books.
- Add new books.
- Search books by title or author.
- Register library members.
- Borrow available books.
- Return borrowed books.
- List currently borrowed books.
- Save and load data using CSV files.
- Handle errors and invalid operations.

## Technologies

- Python 3
- Object-Oriented Programming (OOP)
- CSV
- pathlib

## Project Structure

```text
Azerbaijan-Library-Management-System/
│
├── main.py
├── book.py
├── member.py
├── librarian.py
├── library.py
├── storage.py
│
├── books.csv
├── members.csv
├── loans.csv
│
└── README.md
```

## Installation

1. Install Python 3.8 or later.
2. Open the project folder in Visual Studio Code.
3. Open the integrated terminal.
4. Run the following command:

```bash
python main.py
```

Alternatively:

```bash
python3 main.py
```

## Application Menu

```text
AZERBAIJAN LIBRARY MANAGEMENT SYSTEM

1. List all books
2. Add a book
3. Search books
4. Register a member
5. Borrow a book
6. Return a book
7. List borrowed books
8. Exit
```

## File Descriptions

- **main.py:** Main application and user interface.
- **book.py:** Book class and book operations.
- **member.py:** Member class and contact information.
- **librarian.py:** Librarian administrative operations.
- **library.py:** Main library management logic.
- **storage.py:** CSV data storage operations.
- **books.csv:** Book records.
- **members.csv:** Member records.
- **loans.csv:** Active loan records.

## Data Management

Data is stored in CSV files (books.csv, members.csv, loans.csv) so changes are persisted between application sessions.

- **books.csv** stores book IDs, titles, authors, and availability.
- **members.csv** stores member IDs, names, and email addresses.
- **loans.csv** stores active borrowing records.

Data is read from CSV files automatically when the app is started and data is written back to CSV files whenever anything changes.

## Error Handling

The application handles:

- Duplicate book IDs.
- Duplicate member IDs.
- Books that are already borrowed.
- Books that do not exist.
- Invalid member IDs.
- Invalid email addresses.
- Returning books without an active loan.
- Invalid menu selections.

## Sample Books

Some sample books will be automatically added when the app is started for the first time:

- Ali and Nino – Kurban Said
- The Book of Dede Korkut – Anonymous
- Leyli and Majnun – Nizami Ganjavi
- Pride and Prejudice – Jane Austen
- 1984 – George Orwell
- The Hobbit – J. R. R. Tolkien

## Conclusion

The Azerbaijan Library Management System demonstrates how Python and Object-Oriented Programming can be utilised to develop a simple library management system featuring basic library functionalities and CSV data storage.
