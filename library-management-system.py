"""
Project 1: Library Management System

Build a console-based system with these classes:

Book (title, author, isbn, is_available)
Member (name, member_id, borrowed_books list)
Library (manages collection of books and members)

Core features to implement:

Add/remove books from the library
Register new members
Borrow a book (check availability, update status, add to member's borrowed list)
Return a book (update availability, remove from member's list)
Search books by title/author
Display all currently borrowed books
"""
import json
import os
class Book:
    def __init__(self,title: str, author: str, isbn: str) ->None:
        self.title=title
        self.author=author
        self.isbn=isbn
        self.is_available=True
    def __str__(self) ->str:
        return f"BOOK {self.title} BY {self.author} "
class Member:
    def __init__(self,name: str,member_id:str) -> None:
        self.name=name
        self.member_id=member_id
        self.borrowed_books: list[Book]=[]
    def borrow_book(self,book:Book) ->None:
        self.borrowed_books.append(book)
    def return_book(self,book:Book) ->None:
        self.borrowed_books.remove(book)
    def __str__(self) ->str:
        return f"{self.name} (ID: {self.member_id}) {len(self.borrowed_books)}-book borrowed"
class Library:
    def __init__(self) ->None:
        self.books: list[Book]=[]
        self.members: list[Member]=[]
    def add_book(self,book:Book) ->None:
        for b in self.books:
            if b.isbn==book.isbn:
                print(f"A BOOK WITH isbn :{book.isbn}  ALREADY EXISTS")
                return
        self.books.append(book)
    def remove_book(self,isbn:str) -> None:
        for i,book in enumerate(self.books):
            if book.isbn==isbn:
                deleted=self.books.pop(i)
                print(f"Title :{deleted.title}, Author :{deleted.author}, isbn:{deleted.isbn} \nDeleted successfully!")
                return None
            
        print(f"BOOK NOT FOUND\n\n")
        return None
    def register_member(self,member:Member) ->None:
        for r in self.members:
            if r.member_id==member.member_id:
                print(f"A MEMBER WITH MEMBER_ID:{member.member_id}  ALREADY EXISTS")
                return
        self.members.append(member)
        print("MEMBER REGISTERED SUCCESSFULLY")
    def member_already_exist(self,search:str) ->Member|None:
        for member in self.members:
            if(member.name.lower()==search.lower() or 
               member.member_id==search):
                return member
        return None
    def find_book(self,search:str) ->list[Book]:
        result=[]
        for book in self.books:#search.lower() in book.title.lower()
            if (search.lower() in book.title.lower() or 
                search.lower() in book.author.lower() or
                book.isbn==search):
                result.append(book)
        return result
    def borrow_book(self,member:Member,isbn:str) ->None:
        for book in self.books:
            if book.isbn==isbn:
                if book.is_available:
                    print(f" Title :{book.title} is available")
                    book.is_available=False
                    member.borrow_book(book)
                    print("\n borrowed successfully\n")
                    return 
                else :
                    print("\n book already taken\n")
                    return

        print(f" book NOT AVAILABLE in our library")
    def return_book(self,member:Member,isbn:str) ->None:
        for book in self.books:
            if book.isbn==isbn:
                if book in member.borrowed_books:
                    book.is_available = True
                    member.return_book(book)

                    print("Book returned successfully")
                    return

                print("You have not borrowed this book")
                return

        print("This book does not belong to our library")                    
    def display_available_book(self) ->None:
        found=False
        for book in self.books:
            if book.is_available:
                print(f"Title:{book.title},  Author:{book.author},  isbn: {book.isbn} \n")   
                found=True
        if not found:
            print("NO BOOKS ARE AVAILABLE")
    def display_borrow_book(self) ->None:
        found=False
        for book in self.books:
            if not book.is_available:
                print(f"Title:{book.title}, Author: {book.author}, isbn:{book.isbn}\n")
                found=True
        if not found:
            print("NO BOOKS BORROWED")

# json
    def save_data(self,filename:str) ->None:#conver into dictionary
        books_data=[]
        for book in self.books:
            books_data.append(
        {
            "title": book.title,
            "author": book.author,
            "isbn": book.isbn,
            "is_available": book.is_available
        })
        members_data=[]
        for member in self.members:
            members_data.append(
        {
            "name": member.name,
            "member_id": member.member_id,
            "borrowed_books": [book.isbn for book in member.borrowed_books]#storing isbn only
        })
        data={
                "books":books_data,
                "members":members_data
           }
        with open(filename,"w")as file:
            json.dump(data,file,indent=4)
    def load_data(self,filename:str) ->None:
        with open(filename,"r")as file:
            data=json.load(file)

        self.books.clear()
        self.members.clear()
        for book_data in data["books"]:
            book=Book(
                book_data["title"],
                book_data["author"],
                book_data["isbn"]
            )
            book.is_available=book_data["is_available"]
            self.books.append(book)
        for member_data in data["members"]:
            member=Member(
                member_data["name"],
                member_data["member_id"]
            )
            for isbn in member_data["borrowed_books"]:
                for book in self.books:
                    if isbn==book.isbn:
                        member.borrowed_books.append(book)
            self.members.append(member)


def add_remove(library:Library) ->None:
    run=True
    while(run):
        try:
            key=int(input("\n1. Add books from the library" \
            "\n2. Remove books from the library \n" \
            "select option :"))
            match key:
                case 1:
                    title=input("enter the title : ")
                    author=input("enter the author  : ")
                    isbn=input("enter the isbn : ")
                    book=Book(title,author,isbn)
                    library.add_book(book)
                    run=False
                case 2:
                    isbn=input("enter isbn  :")
                    library.remove_book(isbn)
                    run=False
                case _:
                     print("Invalid option")
        except ValueError:
            print("invalid input")
def member_reg(library:Library) ->None:
    print("\n1. Member already exist" \
    "\n2. Register new members")
    try:
        key=int(input("select option : "))
        if key== 1:
            search=input("enter your name or member_id  :")
            member=library.member_already_exist(search)
            if(member==None):
                print("\nYOU ARE NOT AN EXISTING MEMBER!" \
                "\nRegister as new member")
                return
            else:
                print(f"WELCOME BACK ,{member.name}!")

        elif key==2:
            name=input("enter your name  : ")
            id=input("enter your member id  :")
            member=Member(name,id)
            library.register_member(member)
            print(f"Name :{name } ,ID : {id} registered successfully")  
        else: print("Invalid option")   
    except ValueError:
        print("invalid key")
def borrow(library:Library) ->None:
    run=True
    while(run):
        try:
            print("\n1. check availability " \
            "\n2. add to member's borrowed list")
            key=int(input("select option : "))
            if(key==1):
                library.display_available_book()
                run=False
            elif key==2:
                search=input("enter your name or member_id : ")
                member=library.member_already_exist(search)
                if member==None:
                    print("\nYOU ARE NOT AN EXISTING MEMBER! ")
                    return
                isbn=input("enter the isbn of book")
                library.borrow_book(member,isbn)
                run=False
            else: print("Invalid option")
        except ValueError:
            print("invalid inputs")
    







def main_menu(library:Library) ->None:
    stop=False
    while(stop==False):
        print("\n ===== Library Management System =====  ")
        print("\n1. Add/remove books from the library " \
        "\n2. Register new members/ check already a member " \
        "\n3. Borrow a book (check availability, update status, add to member's borrowed list)" \
        "\n4. Return a book (update availability, remove from member's list)" \
        "\n5. Search books by title/author" \
        "\n6. Display all currently borrowed books" \
        "\n7. Exit the main menu")


        try:
            key = int(input("Select an option: "))
        except ValueError:
            print("Please enter a number!")
            continue

        match key :
            case 1:
                add_remove(library)
            case 2:
                member_reg(library)
            case 3:
                borrow(library)
            case 4:
                search=input("enter you name or member_id")
                member=library.member_already_exist(search)
                if member==None:
                    print("\nYOU ARE NOT AN EXISTING MEMBER!")
                    continue
                isbn=input("enter your isbn")
                library.return_book(member,isbn)
                
            case 5:
                search=input("enter  TITLE/AUTHOR/isbn of the book : ")
                result=library.find_book(search)
                if result:
                    for book in result:
                        print(book)
                else:
                    print("book not found")
            case 6:
                library.display_borrow_book()
            case 7:
                library.save_data("library.json")
                print("Data saved successfully.")
                stop=True
            case _:
                print("\n Invalid input, please try again\n\n")

     
if __name__ == "__main__":
    library = Library()

    if os.path.exists("library.json"):
        library.load_data("library.json")

    main_menu(library)
            



