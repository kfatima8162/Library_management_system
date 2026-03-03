# Library Management System 
class BOOK : 
     def __init__(self,b_id,b_name, author):
        self.Book_id = b_id
        self.Name =b_name
        self.Author = author

 
class USER: 
    def __init__(self,u_name,year,sem,u_id,u_password,u_email,u_mobile):
        self.Name=u_name
        self.Year=year
        self.Sem=sem
        self.User_id=u_id
        self.Password=u_password
        self.Email=u_email
        self.Mobile=u_mobile

class RECORD:
    def __init__(self,b_id,given_to,issue_date,return_date):
        self.Book_id=b_id
        self.Given_to=given_to
        self.Issue_date=issue_date
        self.Return_date=return_date

class HISTORY:
   def __init__(self,book_issue_history,fine_collected,u_id,book_id):
       self.Book_issue_history=book_issue_history
       self.Fine_collected=fine_collected
       self.User_ID=u_id
       self.Book_id=book_id

class admin:
    def __init__(self):
        self.books = []
        self.users=[]

    def add_book(self,book):
        self.books.append(book)
        print("Book added successfully!")

    def add_user(self,user):
        self.users.append(user)
        print("User added Successfully! ")

    def del_user(self,u_id,u_password):
        for user in self.users:

            if user.User_id == u_id and user.Password == u_password:
                self.users.remove(user)
                print("User deleted Successfully!")
                return
            
    def del_book(self,book):
        self.books.remove(book)
        print("Book deleted successfully!")

    def display_users(self):
        for user in self.users:
            print(user.Name, user.Year, user.Sem, user.User_id, user.Password, user.Email, user.Mobile)

    def display_books(self):
        for book in self.books:
           print(book.Book_id,book.Name,book.Author)

#--main program--
admin=admin()
while True:
    print("\n1. Add User")
    print("2. Add Book")
    print("3. Delete User")
    print("4. Delete Book")
    print("5. Display Users")
    print("6. Display Books")
    print("7. Exit")
    choice = input("Enter choice: ")

    if choice=='1' :
     u_name=input('Enter your name:')
     year=int(input('Enter current year:'))
     sem=int(input("enter current semester"))
     u_id=input("Enter your user ID:")
     u_password=input("Enter password:")
     u_email=input("Enter email ID:")
     u_mobile=int(input("Mobile number:"))
     user=USER(u_name,year,sem,u_id,u_password,u_email,u_mobile)
     admin.add_user(user)
    
    if choice=='2':
     b_id = int(input("Enter Book ID: "))
     b_name = input("Enter Title: ")
     author = input("Enter Author: ")
     book=BOOK(b_id,b_name,author)
     admin.add_book(book)

    if choice=='3':
     u_id=input("Enter user ID:")
     u_password=input("Enter password:")
     admin.del_user(u_id,u_password)

    if choice=='4':
     b_id = int(input("Enter Book ID: "))
     b_name = input("Enter Title: ")
     author = input("Enter Author: ")
     book=BOOK(b_id,b_name,author)
     admin.del_book(book)

    if choice=='5':
     admin.display_users()

    if choice=='6':
     admin.display_books()

    if choice=='7':
     print("Exited from Library Management System." )
     break 
