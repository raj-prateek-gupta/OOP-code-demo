class Book:

  def __init__(self,id,title,author):

    self.id = id
    self.title = title
    self.author = author
    self.available = True

  def display_info(self):
    status = "Available" if self.available else "Not Available" 
    print(f"{self.id} | Title:{self.title} | Author: {self.author} |status: {status}") 

class Library:
  def __init__(self):
    self.books = []

  def display_book(self):
    if not self.books:
      print("No books in the library")  
    else:
      print("Books in the Library")
      for book in self.books:
        book.display_info()

      
  def add_book(self,book):
      self.books.append(book)
      print("Book added successfully")

  def remove_book(self,book_id):
    found = False
    for book in self.books:
      if book.id == book_id:
        found = True
        self.books.remove(book)
        print("Book removed successfully")
    if not found :
      print("Book not found")    


  def borrow_book(self,book_id):
    found = False
    for book in self.books:
      if book.id == book_id:
        found = True
        if book.available == True:
          book.available = False
          print("Book issued successfully")
        else:
          print("Sorry book is not available")  
    if not found:
      print("Book not found")
            
  def return_book(self,book_id):
    found = False
    for book in self.books:
      if book.id == book_id:
        found = True
        if book.available == False:
          book.available = True
          print("Book returned Successfully")
    if not found:
      print("Book not found")


class User:

  def __init__(self,name,user_id,borowed_books=None):
    self.name = name
    self.user_id = user_id
    self.borowed_books = borowed_books if borowed_books is not None else []

  def display_user_info(self):
    print(f"user name: {self.name} | user_id: {self.user_id}")  

  def display_borowed_books(self):
    found = False
    if not self.borowed_books:
      print("You borowed nothing")
    else:
      for book in self.borowed_books:
        book.display_info()
        
    
        

  



book1 = Book(101, "1984", "George Orwell")
book2 = Book(102, "To Kill a Mockingbird", "Harper Lee")
book3 = Book(103, "1984", "George Orwell")
book4 = Book(104, "Pride and Prejudice", "Jane Austen")
book5 = Book(105, "The Hobbit", "J.R.R. Tolkien")
book6 = Book(106, "Crime and Punishment", "Fyodor Dostoevsky")




u1 = User("Prateek",40,[book1,book2])
u2 = User("Prateek",40,[book4])
# u1.display_user_info()


u1.borowed_books.append(book3)
u2.borowed_books.append(book3)

u1.display_borowed_books()
print("-"*100)
u2.display_borowed_books()


