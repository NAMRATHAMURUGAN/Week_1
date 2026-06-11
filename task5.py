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
            print(f"'{title}' is already in the library catalog.")
        else:
            self.books[title] = Book(title, author)
            print(f"Successfully added '{title}' to the library.")

    def checkout_book(self, title):
        if title not in self.books:
            print(f"Error: '{title}' is not available in this library.")
            return
        
        book = self.books[title]
        if book.is_checked_out:
            print(f"Book not available: '{title}' is already checked out.")
        else:
            book.is_checked_out = True
            print(f"Successfully checked out '{title}'.")

    def return_book(self, title):
        if title not in self.books:
            print(f"Error: '{title}' does not belong to this library system.")
            return
        
        book = self.books[title]
        if not book.is_checked_out:
            print(f"'{title}' was not checked out.")
        else:
            book.is_checked_out = False
            print(f"Successfully returned '{title}'.")

    def display_books(self):
        print("\n===== Library Catalog =====")
        if not self.books:
            print("The library is currently empty.")
            return
            
        for title, book in self.books.items():
            status = "Checked Out" if book.is_checked_out else "Available"
            print(f"Building: {book.title} | Author: {book.author} | Status: [{status}]")
        print("===========================\n")


if __name__ == "__main__":
    my_library = Library()
    
    my_library.add_book("The Hobbit", "J.R.R. Tolkien")
    my_library.add_book("1984", "George Orwell")
    
    my_library.display_books()
    
    my_library.checkout_book("1984")
    my_library.checkout_book("1984")
    
    my_library.display_books()
    
    my_library.return_book("1984")
    
    my_library.display_books()