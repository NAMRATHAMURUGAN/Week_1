#Task:ConsoleLibraryManagement System

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_checked_out = False


class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, title, author):
        if title in self.books:
            print(f"\nError: '{title}' is already in the library catalog.")
        else:
            self.books[title] = Book(title, author)
            print(f"\nSuccessfully added '{title}' by {author} to the library.")

    def checkout_book(self, title):
        if title not in self.books:
            print(f"\nError: '{title}' is not available in this library.")
            return
        
        book = self.books[title]
        if book.is_checked_out:
            print(f"\nBook not available: '{title}' is already checked out!")
        else:
            book.is_checked_out = True
            print(f"\nSuccessfully checked out '{title}'. Enjoy your reading!")

    def return_book(self, title):
        if title not in self.books:
            print(f"\nError: '{title}' does not belong to this library system.")
            return
        
        book = self.books[title]
        if not book.is_checked_out:
            print(f"\nNotification: '{title}' was not checked out. It's already here.")
        else:
            book.is_checked_out = False
            print(f"\nSuccessfully returned '{title}'. Thank you!")

    def display_books(self):
        print("\n==================== LIBRARY CATALOG ====================")
        if not self.books:
            print("The library is currently empty.")
            print("=========================================================")
            return
            
        for title, book in sorted(self.books.items()):
            status = "Checked Out" if book.is_checked_out else "Available"
            print(f"Title: {book.title:<22} | Author: {book.author:<15} | Status: [{status}]")
        print("=========================================================\n")


def run_library_system():
    library = Library()

    while True:
        print("\n===== SYSTEM MENU =====")
        print("1. Add a New Book")
        print("2. Check Out a Book")
        print("3. Return a Book")
        print("4. Display All Books")
        print("5. Exit System")
        print("=======================")
        
        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            print("\n--- Add Book ---")
            title = input("Enter book title: ").strip()
            author = input("Enter book author: ").strip()
            if title and author:
                library.add_book(title, author)
            else:
                print("\nError: Title and Author cannot be empty.")

        elif choice == "2":
            print("\n--- Check Out Book ---")
            title = input("Enter the title of the book to check out: ").strip()
            if title:
                library.checkout_book(title)
            else:
                print("\nError: Book title cannot be empty.")

        elif choice == "3":
            print("\n--- Return Book ---")
            title = input("Enter the title of the book to return: ").strip()
            if title:
                library.return_book(title)
            else:
                print("\nError: Book title cannot be empty.")

        elif choice == "4":
            library.display_books()

        elif choice == "5":
            print("\nData cleared. Thank you for using the Library Management System!")
            break

        else:
            print("\nError: Invalid choice! Please select a valid number between 1 and 5.")


if __name__ == "__main__":
    run_library_system()