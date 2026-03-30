from crud import *
import re


def show_menu():
    """
    Displays the main menu options for the library system.
    """
    print("\n--- LIBRARY SYSTEM ---")
    print("1. Add Book")
    print("2. List Books")
    print("3. Search Book")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. Delete Book")
    print("7. Show Available Books")
    print("8. Exit")


def read_positive_int(message):
    """
    Reads and validates a positive integer from user input.
    """
    while True:
        try:
            value = int(input(message))
            if value <= 0:
                print("Must be a positive integer.")
            else:
                return value
        except ValueError:
            print("Invalid input. Must be an integer.")


def read_text(message):
    """
    Reads and validates text input.

    - Cannot be empty
    - Cannot be only numbers
    - Only letters, numbers and spaces allowed
    """
    while True:
        text = input(message).strip()

        if not text:
            print("Field cannot be empty.")
            continue

        if text.isdigit():
            print("Cannot contain only numbers.")
            continue

        valid = True
        for c in text:
            if not (c.isalpha() or c.isdigit() or c.isspace()):
                valid = False
                break

        if not valid:
            print("Invalid format. Only letters, numbers, and spaces.")
            continue

        return text


def get_book_data():
    """
    Collects and validates book data.
    """
    return {
        "id": read_positive_int("Book ID: "),
        "title": read_text("Title: "),
        "author": read_text("Author: "),
        "genre": read_text("Genre: "),
        "status": "available",
    }


if __name__ == "__main__":
    """
    Main program loop for library system.
    """
    while True:
        show_menu()
        option = input("Choose an option: ")

        if option == "1":
            data = get_book_data()
            if create_book(data):
                print("Book added successfully.")

        elif option == "2":
            books = read_books()
            if books:
                print("\n📚 BOOK LIST:")
                for b in books:
                    print(b)
            else:
                print("No books found.")

        elif option == "3":
            mode = input("Search by (1) ID (2) Title (3) Author: ")

            if mode == "1":
                try:
                    book_id = int(input("Book ID: "))
                    print(find_book_by_id(book_id) or "Not found.")
                except ValueError:
                    print("Invalid ID.")

            elif mode == "2":
                title = read_text("Title: ")
                results = find_book_by_title(title)
                print(results if results else "No results.")

            elif mode == "3":
                author = read_text("Author: ")
                results = find_book_by_author(author)
                print(results if results else "No results.")

        elif option == "4":
            try:
                book_id = int(input("Book ID to borrow: "))
                print("Borrowed." if lend_book(book_id) else "Error: Not found")
            except ValueError:
                print("Invalid ID.")

        elif option == "5":
            try:
                book_id = int(input("Book ID to return: "))
                print("Returned." if return_book(book_id) else "Error.")
            except ValueError:
                print("Invalid ID.")

        elif option == "6":
            try:
                book_id = int(input("Book ID to delete: "))
                print("Deleted." if delete_book(book_id) else "Cannot delete.")
            except ValueError:
                print("Invalid ID.")

        elif option == "7":
            list_available_books()

        elif option == "8":
            print("Goodbye!")
            break

        else:
            print("Invalid option.")
