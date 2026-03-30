import csv
import os

DATA_FILE = os.path.join("data", "books.csv")


def read_books():
    """
    Reads all books from the CSV file.

    Returns:
        list: List of book dictionaries.
    """
    if not os.path.isfile(DATA_FILE):
        return []

    with open(DATA_FILE, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def create_book(book_data):
    """
    Creates a new book.

    Validates:
    - Unique ID

    Returns:
        bool
    """
    books = read_books()

    for book in books:
        if book["id"] == str(book_data["id"]):
            print("Error: Book ID already exists.")
            return False

    file_exists = os.path.isfile(DATA_FILE)

    with open(DATA_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=book_data.keys())

        if not file_exists:
            writer.writeheader()

        writer.writerow(book_data)

    return True


def update_books_file(books):
    """
    Rewrites the CSV file with updated book list.
    """
    with open(DATA_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=books[0].keys())
        writer.writeheader()
        writer.writerows(books)


def find_book_by_id(book_id):
    """
    Finds a book by ID.
    """
    books = read_books()

    for book in books:
        if book["id"] == str(book_id):
            return book

    return None


def find_book_by_title(title):
    """
    Finds books by title.
    """
    books = read_books()
    return [b for b in books if b["title"].lower() == title.lower()]


def find_book_by_author(author):
    """
    Finds books by author.
    """
    books = read_books()
    return [b for b in books if b["author"].lower() == author.lower()]


def lend_book(book_id):
    """
    Marks a book as 'borrowed'.
    """
    books = read_books()

    for book in books:
        if book["id"] == str(book_id):
            if book["status"] == "borrowed":
                print("Book is already borrowed.")
                return False
            book["status"] = "borrowed"
            update_books_file(books)
            return True

    return False


def return_book(book_id):
    """
    Marks a book as 'available'.
    """
    books = read_books()

    for book in books:
        if book["id"] == str(book_id):
            book["status"] = "available"
            update_books_file(books)
            return True

    return False


def delete_book(book_id):
    """
    Deletes a book only if it is available.
    """
    books = read_books()

    for book in books:
        if book["id"] == str(book_id):
            if book["status"] != "available":
                print("Cannot delete a borrowed book.")
                return False

    new_books = [b for b in books if b["id"] != str(book_id)]

    if len(new_books) != len(books):
        update_books_file(new_books)
        return True

    return False


def list_available_books():
    """
    Lists only available books.
    """
    books = read_books()

    available = [b for b in books if b["status"] == "available"]

    if not available:
        print("No available books.")
        return

    print("\nAVAILABLE BOOKS:")
    for b in available:
        print(f"{b['id']} | {b['title']} | {b['author']} | {b['genre']}")
