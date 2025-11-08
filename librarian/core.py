"#Main logic"

from typing import List, Optional

from .models import Book


class Library:
    def __init__(self, name: str):
        self.name = name
        self.books: List[Book] = []

    def add_book(self, book: Book):
        self.books.append(book)

    def find_book_by_title(self, title: str) -> Optional[Book]:
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def all_books(self):
        for book in self.books:
            print(f"{book.title} -- {book.author} ")

    def find_book_by_author(self,author:str)->Optional[Book]:
        for book in self.books:
            if book.author.lower() == author.lower():
                return book
        return None
    
    def salomlash(self,name: str)->str | int:
        print("qalesan")
    


# with open("my_file.txt","w") as f:
#     f.write("Hello ybanlar")

# with open("my_file.txt","r+") as f:
#     print(f.read())

lines_to_write=["First line","Second line","third line"]

with open("my_file.txt","w") as f:
    for line in lines_to_write:
        f.write(line+"\n")

with open("my_file.txt","a") as f:
    f.write("New line was appended")

with open("my_file.txt","r") as f:
    print(f.read())





# a_navoiy=Library("Alisher Navoiy")

# a_navoiy.add_book(Book("Ikki eshik orasi","O'tkir Hoshimov",True))
# a_navoiy.add_book(Book("Tinchlik","Kimdirdayey",False))
# a_navoiy.add_book(Book("hayot oldinda","zaybaley uhla",True))


# a_navoiy.all_books()
