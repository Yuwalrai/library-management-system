import json
import datetime
# for handling forcefully exiting the program in case you use string or char in int input
def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("❌ Please enter a valid number")

class Book :
    def __init__(self,book_id,title,author,genre):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.genre = genre
        self.availability = True
        
    def to_dict (self) :
       return {
                "book_id": self.book_id,
                "title": self.title,
                "author": self.author,
                "genre": self.genre,
                "availability": self.availability
             }


class User :
    def __init__(self,user_id,name,contact):
        self.user_id = user_id
        self.name = name    
        self.contact = contact
        self.borrowed_books = []

    def to_dict(self) :
        borrow_list = []

        for borrow_info in self.borrowed_books:
            borrow_list.append({
                "book_id": borrow_info["book"].book_id,
                "borrow_date": str(borrow_info["borrow_date"]),
                "due_date": str(borrow_info["due_date"])
            })
        return {
        "user_id" : self.user_id,
        "name" : self.name,
        "contact" : self.contact,
        "borrowed_books" : borrow_list
        }


class Library :
    def __init__(self):
        self.book_list = []
        self.user_list = []
        
    def add_book(self,book_id,title,author,genre) :
        for book in self.book_list:
            if book.book_id == book_id:
                print(f"❌ Error: Book ID {book_id} already exists!")
                return 
        b1 = Book(book_id,title,author,genre)  
        self.book_list.append(b1)  

    def remove_book(self,target_book_id):
        for book in self.book_list :
            if target_book_id == book.book_id :
                self.book_list.remove(book)
                print(f"{book.title} has been deleted successfully!")
                break

    def add_user(self,user_id,name,contact):
        for user in self.user_list:
            if user.user_id == user_id:
                print(f"❌ Error: User ID {user_id} already exists!")
                return
        u1 = User(user_id,name,contact)
        self.user_list.append(u1)

    def remove_user(self,target_user_id) :
        for user in self.user_list :
            if target_user_id == user.user_id :
                self.user_list.remove(user)
                print(f"{user.name} has been deleted successfully!")
                break

    def borrow_book(self,search_book_id,search_user_id):
        found_book = None
        found_user = None
        today = datetime.datetime.now()
        next_week = today + datetime.timedelta(days=7)
        for book in self.book_list :
            if search_book_id == book.book_id :
                found_book = book
                break
        for user in self.user_list :
            if search_user_id == user.user_id :
                found_user = user
                break
        if found_user and found_book :
            if found_book.availability :
                borrow_info = {
                    "book": found_book,
                    "borrow_date": today,
                    "due_date": next_week
                }
                found_user.borrowed_books.append(borrow_info)
                found_book.availability = False
                print("Book is successfully borrowed by",user.name)
            else :
                print("Book not available")
        else :
            print("Book or User not found")

    def return_book(self,target_user_id,target_book_id):
        for user in self.user_list :
            if target_user_id == user.user_id :
                for  borrow_info in user.borrowed_books:
                    if target_book_id == borrow_info["book"].book_id :
                        user.borrowed_books.remove( borrow_info)
                        borrow_info["book"].availability = True
                        print("Book is successfully returned!")
                        break
                    else :
                        print("There is no book to be returned!")
                break

    def view_books(self):
        for book in self.book_list :
            status = "Available" if book.availability else "Borrowed"
            print(f"[{book.book_id}] {book.title} by {book.author} | {book.genre} | {status}")
            print("--------------------------------")

    def view_users(self):
        for user in self.user_list :
            borrowed_list = []
            for u in user.borrowed_books :
                borrowed_list.append( f'{u["book"].title} (Due: {u["due_date"]})')
            if  borrowed_list:
                print(f"[{user.user_id}]| {user.name}  | {user.contact} | Borrowed books:{", ".join(borrowed_list)}")
            else :
                print(f"[{user.user_id}]| {user.name}  | {user.contact} | Borrowed books: None")
            print("--------------------------------")

    def search_users(self,target_user) :
        for user in self.user_list :
            if user.name.lower().strip() == target_user.lower().strip():  
                borrowed_list = []
                for u in user.borrowed_books :
                    borrowed_list.append(u["book"].title)
                if  borrowed_list:
                    print(f"[{user.user_id}]| {user.name}  | {user.contact} | Borrowed books:{", ".join(borrowed_list)}")
                else :
                    print(f"[{user.user_id}]| {user.name}  | {user.contact} | Borrowed books: None")
                print("--------------------------------")
            else:
                print(target_user,"❌ User not found")
                break

    def search_books(self,target_book) :
        for book in self.book_list :
            if book.title.lower().strip() == target_book.lower().strip():
                status = "Available" if book.availability else "Borrowed"
                print(f"[{book.book_id}] {book.title} by {book.author} | {book.genre} | {status}")
                print("--------------------------------")
            else:
                print(target_book,"❌ Book not found")
                break

    def save_data(self):
        all_books = []
        for book in self.book_list :
            all_books.append(book.to_dict())
        
        all_users = []
        for user in self.user_list :
            all_users.append(user.to_dict())
            
        final_data = {
            "books": all_books,
            "users": all_users
        }

        with open ("library_sys.json","w") as file :
            json.dump(final_data, file, indent=4)
        

library = Library()

try:
    with open("library_sys.json","r") as file:
        all_data = json.load(file)
except FileNotFoundError :
    print("ℹ️ No save file found. Starting with an empty library.")
    all_data = {"books": [], "users": []}


library.book_list = []
library.user_list = []

book_map = {}
for book in all_data["books"]:
    b1 = Book(book["book_id"], 
    book["title"], 
    book["author"], 
    book["genre"])
    b1.availability = book["availability"]
    library.book_list.append(b1)

    book_map[b1.book_id] = b1

for  user in all_data["users"]:
    u1 = User(user["user_id"],
              user["name"],
              user["contact"])
    for borrow_info in user["borrowed_books"]:

        book_id = borrow_info["book_id"]

        if book_id in book_map:

            borrow_record = {
                "book": book_map[book_id],
                "borrow_date": borrow_info["borrow_date"],
                "due_date": borrow_info["due_date"]
            }

            u1.borrowed_books.append(borrow_record) 
    library.user_list.append(u1)

while True:

    print("\n1. Add Book")
    print("2. Add User")    
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. View Books")
    print("6. View Users")
    print("7. Remove User")
    print("8. Search User")
    print("9. Search Book")
    print("10. Save & Exit")


    choice = get_int("Enter choice from the given below number: ")

    if choice not in range(1, 11):
        print("Please enter a number between 1 and 10")
        continue

    if choice == 1 :
        book_id =  get_int("Please enter the book id:")
        title = input("Please enter the book title:")
        author = input("Please enter the book author name:")
        genre = input("Please enter the book genre:")
        library.add_book(book_id,title,author,genre)
        library.save_data()

    elif choice == 2 :
        user_id = get_int("Please enter the user id:")
        name = input("Please enter the user name:")
        contact = get_int("Please enter the user contact:")
        library.add_user(user_id,name,contact)
        library.save_data()

    elif choice == 3 :
        search_book_id = get_int("Please enter the book id that is to be borrowed:")
        search_user_id = get_int("Please enter the user id :")
        library.borrow_book(search_book_id,search_user_id)
        library.save_data()

    elif choice == 4 :
        target_book_id = get_int("Please enter the book id that is to be returned:")
        target_user_id = get_int("Please enter the user id :")
        library.return_book(target_user_id,target_book_id)
        library.save_data()

    elif choice == 5 :
        library.view_books()

    elif choice == 6 :
        library.view_users()

    elif choice == 7  :
        target_user_id = get_int("Please enter the user id that is to be deleted:")
        library.remove_user(target_user_id)

    elif choice == 8 :
        target_user = input("Please enter the user name:")
        library.search_users(target_user)

    elif choice == 9 :
        target_book = input("Please enter the book title:")
        library.search_books(target_book)

    elif choice == 10 :
        print("Exiting the program!")
        break