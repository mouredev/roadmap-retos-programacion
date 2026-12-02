"""
SOLID - SRP
"""

# Incorrect


class User_incorrect:
    def __init__(self, name, email) -> None:
        self.name = name
        self.email = email

    def save_to_database(self):
        pass

    def send_email(self):
        pass


# Correct


class User_correct:
    def __init__(self, name, email) -> None:
        self.name = name
        self.email = email


class User_Service:
    def save_to_database(self, user):
        pass


class Email_Service:
    def send_email(self, email, message):
        pass


"""
EXTRA EXERCISE
"""


# Incorrect
class Library_incorrect:
    def __init__(self) -> None:
        self.books = []
        self.users = []
        self.loans = []

    def add_book(self, title, author, copies):
        self.books.append({"title": title, "author": author, "copies": copies})

    def add_user(self, name, id, email):
        self.users.append({"name": name, "id": id, "email": email})

    def loan_book(self, user_id, book_title):
        for book in self.books:
            if book["title"] == book_title and book["copies"] > 0:
                book["copies"] -= 1
                self.loans.append({"user_id": user_id, "book_title": book_title})
                return True
        return False

    def return_book(self, user_id, book_title):
        for loan in self.loans:
            if loan["user_id"] == user_id and loan["book_title"] == book_title:
                self.loans.remove(loan)
                for book in self.books:
                    if book["title"] == book_title:
                        book["copies"] += 1
                        return True
        return False


# Correct


class Book:
    def __init__(self, title, author, copies):
        self.title = title
        self.author = author
        self.copies = copies


class User:
    def __init__(self, name, id, email):
        self.name = name
        self.id = id
        self.email = email


class Loan:
    def __init__(self):
        self.loans = []

    def loan_book(self, user, book):
        if book.copies > 0:
            book.copies -= 1
            self.loans.append({"user_id": user.id, "book_title": book.title})
            return True
        return False

    def return_book(self, user, book):
        for loan in self.loans:
            if loan["user_id"] == user.id and loan["book_title"] == book.title:
                self.loans.remove(loan)
                book.copies += 1
                return True
        return False


class Library:
    def __init__(self) -> None:
        self.books = []
        self.users = []
        self.loans_service = Loan()

    def add_book(self, book):
        self.books.append(book)

    def add_user(self, user):
        self.users.append(user)

    def loan_book(self, user_id, book_title):
        user = next((u for u in self.users if u.id == user_id), None)
        book = next((b for b in self.books if b.title == book_title), None)
        if user and book:
            return self.loans_service.loan_book(user, book)
        return False

    def return_book(self, user_id, book_title):
        user = next((u for u in self.users if u.id == user_id), None)
        book = next((b for b in self.books if b.title == book_title), None)
        if user and book:
            return self.loans_service.return_book(user, book)
        return False


# --- Tests ---

if __name__ == "__main__":
    library = Library()

    # Add books
    book1 = Book("Clean Code", "Robert C. Martin", 3)
    book2 = Book("The Pragmatic Programmer", "David Thomas", 1)
    book3 = Book("Design Patterns", "Gang of Four", 2)
    library.add_book(book1)
    library.add_book(book2)
    library.add_book(book3)
    print(f"Books added: {[b.title for b in library.books]}")

    # Add users
    user1 = User("Alice", 1, "alice@example.com")
    user2 = User("Bob", 2, "bob@example.com")
    library.add_user(user1)
    library.add_user(user2)
    print(f"Users added: {[u.name for u in library.users]}")

    # Loan a book
    result = library.loan_book(1, "Clean Code")
    print(f"Alice loans 'Clean Code': {result}")
    print(f"'Clean Code' copies remaining: {book1.copies}")

    # Loan the same book to another user
    result = library.loan_book(2, "Clean Code")
    print(f"Bob loans 'Clean Code': {result}")
    print(f"'Clean Code' copies remaining: {book1.copies}")

    # Loan a book with only one copy
    result = library.loan_book(1, "The Pragmatic Programmer")
    print(f"Alice loans 'The Pragmatic Programmer': {result}")
    print(f"'The Pragmatic Programmer' copies remaining: {book2.copies}")

    # Attempt to loan an exhausted book
    result = library.loan_book(2, "The Pragmatic Programmer")
    print(f"Bob loans 'The Pragmatic Programmer' (no copies left): {result}")

    # Return a book
    result = library.return_book(1, "Clean Code")
    print(f"Alice returns 'Clean Code': {result}")
    print(f"'Clean Code' copies after return: {book1.copies}")

    # Attempt to return a book not on loan
    result = library.return_book(2, "Design Patterns")
    print(f"Bob returns 'Design Patterns' (never loaned): {result}")

    # Loan a non-existent book
    result = library.loan_book(1, "Unknown Book")
    print(f"Alice loans 'Unknown Book': {result}")

    # Loan to a non-existent user
    result = library.loan_book(99, "Clean Code")
    print(f"User 99 loans 'Clean Code': {result}")
