"#Main logic"

import csv
import json
import requests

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
    
# a_navoiy=Library("Alisher Navoiy")

# a_navoiy.add_book(Book("Ikki eshik orasi","O'tkir Hoshimov",True))
# a_navoiy.add_book(Book("Tinchlik","Kimdirdayey",False))
# a_navoiy.add_book(Book("hayot oldinda","zaybaley uhla",True))


# a_navoiy.all_books()




#------------------------------- working with file ---------------------------------



# with open("my_file.txt","w") as f:
#     f.write("Hello ybanlar")

# with open("my_file.txt","r+") as f:
#     print(f.read())

# lines_to_write=["First line","Second line","third line"]

# with open("my_file.txt","w") as f:
#     for line in lines_to_write:
#         f.write(line+"\n")

# with open("my_file.txt","a") as f:
#     f.write("New line was appended")

# with open("my_file.txt","r") as f:
#     print(f.read())






#------------------------------- working with csv files ---------------------------------


# header=["name","department","year_born"]
# employees=[
#     ['Alice','Engineer',1990],
#     ['Bob','Marketing',1985],
#     ['Charlie','Engineer',1992]
# ]

# with open('employees.csv','w',newline='') as f:
#     writer=csv.writer(f)
#     writer.writerow(header)
#     writer.writerows(employees)


# with open('employees.csv','r') as f:
#     reader=csv.reader(f)
#     headers=next(reader)
#     print(f"Header: {headers}")
#     for row in reader:
#         print(f"{row[0]} works in {row[1]} and was born in {row[2]}.")





#------------------------------- working with json files ---------------------------------
# employee_data = {
#     "name": "Alice",
#     "department": "Engineering",
#     "year_born": 1990,
#     "skills": ["Python", "Data Analysis", "Git"]
# }

# with open("alice.json",'w') as f:
#     json.dump(employee_data,f,indent=4)


# with open('alice.json','r') as f:
#     data=json.load(f)

# print(type(data))
# print(data)
# print(f"second skill is {data['skills'][1]}")





#------------------------------- working with API -------------------------------------
# url="https://jsonplaceholder.typicode.com/todos/1"
# response=requests.get(url)
# print(f"Status code: {response.status_code}")
# if response.status_code==200:
#     data=response.json()
#     print(json.dumps(data,indent=2))
# else:print(f"Error: Failed to fetch data. Status code: {response.status_code}")

