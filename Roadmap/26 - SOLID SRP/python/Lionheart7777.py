
# EJERCICIO

# INCORRECTO

class User:
    
    def __init__(self, name, email):
        self.name = name
        self.email = email
        

    def save_to_database(self):
        pass
    

    def send_email(self):
        pass
    

# CORRECTO


class User:
    
    def __init__(self, name, email):
        self.name = name
        self.email = email
        

class UserRepository:
    
    def save_to_database(self, user):
        pass
    

class EmailService:
    
    def send_email(self, email, message):
        pass
    
    
    
#EXTRA


# FORMA INCORRECTA

class Library:
    
    def __init__(self):
        self.books = []
        self.users = []
        self.loans = []
    
    def add_book (self, title, author, copies):
        self.books.append({"título": title, "autor": author, "copias": copies})
    
    def add_user(self, name, id, email):
        self.users.append({"nombre": name, "id": id, "correo": email})
    
    def loan_book(self, user_id, book_title):
        for book in self.books:
            if book["título"] == book_title and book["copias"] > 0:
                book["copias"] -= 1
                self.loans.append(
                    {"user_id": user_id, "book_title": book_title})
                return True
        return False
    
    def return_book(self, user_id, book_title):
        for loan in self.loans:
            if loan["user_id"] == user_id and loan["book_title"] == book_title:
                self.loans.remove(loan)
                for book in self.books:
                    if book["título"] == book_title :
                        book["copias"] += 1
                    return True
        return False     

# FORMA CORRECTA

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
            self.loans.append(
                {"user_id": user.id, "book_title": book.title})
            return True
        return False
    
    def return_book(self, user, book):    
        for loan in self.loans:
            if loan["user_id"] == user.id and loan["book_title"] == book.title:
                self.loans.remove(loan)
                book.copies += 1
                return True
        return False


    
# ALTERNATIVO
"""
class Loan:
    def __init__(self, user, book):
        self.user = user
        self.book = book

class LoanService:
    def __init__(self):
        self.loans = []

    def loan_book(self, user, book):
        if book.copies > 0:
            book.copies -= 1
            self.loans.append(Loan(user, book))
            return True
        return False

    def return_book(self, user, book):
        for loan in self.loans:
            if loan.user.id == user.id and loan.book.title == book.title:    
                self.loans.remove(loan)
                book.copies += 1
                return True
        return False        
"""


class Library:
    
    def __init__(self):
        self.books = []
        self.users = []
        self.loans_service = Loan()
    
    def add_book (self, book):
        self.books.append(book)
    
    def add_user(self, user):
        self.users.append(user)
    
    def loan_book(self, user_id, book_title):
        user = next((member for member in self.users if member.id == user_id), None)
        book = next((textbook for textbook in self.books if textbook.title == book_title), None)
        if user and book:
            return self.loans_service.loan_book(user, book)
        return False
    
    def return_book(self, user_id, book_title):
        user = next((member for member in self.users if member.id == user_id), None)
        book = next((textbook for textbook in self.books if textbook.title == book_title), None)
        if user and book:
            return self.loans_service.return_book(user, book)
        return False
    
    

libro = Book("El Idiota", "Fiodor Dostoyevsky", 1)
usuario = User("Rick", 1, "rick@correo.com")
servicio = Loan()

print(servicio.loan_book(usuario, libro))
print(servicio.loan_book(usuario, libro))

print(servicio.return_book(usuario, libro))
print(libro.copies)

library = Library()
print(type(library.loans_service))
assert isinstance(library.loans_service, Loan)
print("Library inicializada ok.")