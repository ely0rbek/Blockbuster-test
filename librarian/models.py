"#Model fayli"


class Book:
    def __init__(self, title: str, author: str, isbn: str):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_available = True

    def loan_book(self):
        self.is_available = False

    def return_book(self):
        self.is_available = True
