import json
import os

class Book:
    def __init__(self, title, author, total_copies):
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.issued = 0

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "total_copies": self.total_copies,
            "issued": self.issued
        }


class Library:
    def __init__(self, filename="library_data.json"):
        self.filename = filename
        self.books = {}
        self.load_data()

    def add_book(self, title, author, total_copies):
        if title in self.books:
            print("Book already exists!")
        else:
            book = Book(title, author, total_copies)
            self.books[title] = book
            self.save_data()
            print("Book added successfully!")

    def search_book(self, keyword):
        found = False
        for book in self.books.values():
            if keyword.lower() in book.title.lower() or keyword.lower() in book.author.lower():
                print(f"Title: {book.title}, Author: {book.author}, Available: {book.total_copies - book.issued}")
                found = True
        if not found:
            print("No book found.")

    def issue_book(self, title):
        if title in self.books:
            book = self.books[title]
            if book.issued < book.total_copies:
                book.issued += 1
                self.save_data()
                print("Book issued successfully!")
            else:
                print("No copies available.")
        else:
            print("Book not found.")

    def return_book(self, title):
        if title in self.books:
            book = self.books[title]
            if book.issued > 0:
                book.issued -= 1
                self.save_data()
                print("Book returned successfully!")
            else:
                print("All copies already in library.")
        else:
            print("Book not found.")

    def report(self):
        print("\n----- Library Report -----")
        print("Total Books:", len(self.books))
        total_issued = sum(book.issued for book in self.books.values())
        print("Total Issued Books:", total_issued)
        print("--------------------------")

    def save_data(self):
        with open(self.filename, "w") as file:
            json.dump({title: book.to_dict() for title, book in self.books.items()}, file)

    def load_data(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                data = json.load(file)
                for title, details in data.items():
                    book = Book(details["title"], details["author"], details["total_copies"])
                    book.issued = details["issued"]
                    self.books[title] = book


def main():
    library = Library()

    while True:
        print("\n===== Library Menu =====")
        print("1. Add Book")
        print("2. Search Book")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Report")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            title = input("Enter title: ")
            author = input("Enter author: ")
            copies = int(input("Enter number of copies: "))
            library.add_book(title, author, copies)

        elif choice == "2":
            keyword = input("Enter title/author to search: ")
            library.search_book(keyword)

        elif choice == "3":
            title = input("Enter title to issue: ")
            library.issue_book(title)

        elif choice == "4":
            title = input("Enter title to return: ")
            library.return_book(title)

        elif choice == "5":
            library.report()

        elif choice == "6":
            print("Exiting program...")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()