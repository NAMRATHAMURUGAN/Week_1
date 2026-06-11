#Task:ConsoleLibraryManagement System

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_checked_out = False

    def __str__(self):
        status = "Checked Out" if self.is_checked_out else "Available"
        return f"{self.title} by {self.author} - {status}"


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"✅ '{book.title}' added to library.")

    def checkout_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if book.is_checked_out:
                    print("⚠️ Book not available (already checked out).")
                else:
                    book.is_checked_out = True
                    print(f"📖 You checked out '{book.title}'.")
                return
        print("❌ Book not found in library.")

    def return_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if not book.is_checked_out:
                    print("⚠️ Book was not checked out.")
                else:
                    book.is_checked_out = False
                    print(f"🔄 You returned '{book.title}'.")
                return
        print("❌ Book not found in library.")

    def display_books(self):
        if not self.books:
            print("📂 Library is empty.")
        else:
            print("\n--- Library Collection ---")
            for book in self.books:
                print(book)


def main():
    library = Library()

    while True:
        print("\n=== Library Menu ===")
        print("1. Add Book")
        print("2. Checkout Book")
        print("3. Return Book")
        print("4. Display Books")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            title = input("Enter book title: ")
            author = input("Enter author name: ")
            library.add_book(Book(title, author))

        elif choice == "2":
            title = input("Enter book title to checkout: ")
            library.checkout_book(title)

        elif choice == "3":
            title = input("Enter book title to return: ")
            library.return_book(title)

        elif choice == "4":
            library.display_books()

        elif choice == "5":
            print("👋 Exiting Library System. Goodbye!")
            break

        else:
            print("⚠️ Invalid choice. Try again.")


if __name__ == "__main__":
    main()
