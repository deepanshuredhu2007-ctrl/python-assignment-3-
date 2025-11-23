import json
import logging

# Logging configuration
logging.basicConfig(filename='library_manager.log', level=logging.INFO,
                    format='%(asctime)s %(levelname)s:%(message)s')

# Book class
class Book:
    def __init__(self, title, author, isbn, status="available"):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.status = status

    def __str__(self):
        return f"{self.title} by {self.author} | ISBN: {self.isbn} | Status: {self.status}"

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "status": self.status
        }

    def issue(self):
        if self.status == "available":
            self.status = "issued"
            return True
        return False

    def return_book(self):
        if self.status == "issued":
            self.status = "available"
            return True
        return False

    def is_available(self):
        return self.status == "available"

# LibraryInventory class
class LibraryInventory:
    def __init__(self, filename="books.json"):
        self.filename = filename
        self.books = []
        self.load_books()

    def load_books(self):
        try:
            with open(self.filename, "r") as f:
                data = json.load(f)
                self.books = [Book(**book) for book in data]
            logging.info("Loaded book list from file.")
        except FileNotFoundError:
            logging.error("Book file not found, starting with empty inventory.")
            self.books = []
        except Exception as e:
            logging.error(f"Error loading book file: {e}")
            self.books = []

    def save_books(self):
        try:
            with open(self.filename, "w") as f:
                json.dump([book.to_dict() for book in self.books], f, indent=4)
            logging.info("Saved book list to file.")
        except Exception as e:
            logging.error(f"Error saving book file: {e}")

    def add_book(self, book):
        self.books.append(book)
        self.save_books()

    def search_by_title(self, title):
        return [book for book in self.books if title.lower() in book.title.lower()]

    def search_by_isbn(self, isbn):
        return [book for book in self.books if book.isbn == isbn]

    def display_all(self):
        if not self.books:
            print("No books in inventory.")
        for book in self.books:
            print(book)

    def issue_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn and book.issue():
                self.save_books()
                return True
        return False

    def return_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn and book.return_book():
                self.save_books()
                return True
        return False

# CLI application
def main():
    inventory = LibraryInventory()
    while True:
        print("\nLibrary Inventory Manager")
        print("1. Add Book")
        print("2. Issue Book")
        print("3. Return Book")
        print("4. View All Books")
        print("5. Search Book by Title")
        print("6. Search Book by ISBN")
        print("7. Exit")
        choice = input("Enter your choice (1-7): ")
        try:
            if choice == "1":
                title = input("Enter book title: ")
                author = input("Enter author name: ")
                isbn = input("Enter ISBN number: ")
                if not title or not author or not isbn:
                    print("All fields are required!")
                    continue
                if inventory.search_by_isbn(isbn):
                    print("A book with this ISBN already exists.")
                    continue
                book = Book(title, author, isbn)
                inventory.add_book(book)
                print("Book added successfully.")
            elif choice == "2":
                isbn = input("Enter ISBN to issue: ")
                if inventory.issue_book(isbn):
                    print("Book issued.")
                else:
                    print("Book not available or already issued.")
            elif choice == "3":
                isbn = input("Enter ISBN to return: ")
                if inventory.return_book(isbn):
                    print("Book returned.")
                else:
                    print("Book not found or not issued.")
            elif choice == "4":
                inventory.display_all()
            elif choice == "5":
                title = input("Enter title to search: ")
                results = inventory.search_by_title(title)
                if results:
                    for book in results:
                        print(book)
                else:
                    print("No books found with that title.")
            elif choice == "6":
                isbn = input("Enter ISBN to search: ")
                results = inventory.search_by_isbn(isbn)
                if results:
                    for book in results:
                        print(book)
                else:
                    print("No books found with that ISBN.")
            elif choice == "7":
                print("Exiting Library Inventory Manager.")
                break
            else:
                print("Invalid choice. Please select from 1 to 7.")
        except Exception as e:
            print("An error occurred: ", e)
            logging.error(f"Unhandled exception: {e}")

if __name__ == "__main__":
    main()
