# 📚 Library Management System (Python Project)

This is a simple Library Management System made using Python.  
It is a console-based project where users can manage books and users, borrow and return books, and store data using a JSON file.

---

## ✨ What this project does

- Add new books to the library
- Remove books from the system
- Add and remove users
- Borrow books and track them
- Return borrowed books
- Search books by title
- Search users by name
- View all books and users
- Save data so it doesn’t get lost after closing the program

---

## 🧠 What I learned from this project

- Object-Oriented Programming (classes and objects)
- How to structure a real project using OOP
- Working with lists and dictionaries
- File handling using JSON
- Using datetime to track borrow and return dates
- Handling user input in a menu-driven program

---

## 📁 Files in this project

- `library_mgmt_system.py` → main program
- `library_sys.json` → stores all saved data automatically

---

## ⚙️ How it works

- When the program starts, it loads data from the JSON file (if it exists)
- Users can choose options from the menu
- Every action (add, borrow, return, etc.) updates the system
- When exiting, all data is saved back to the JSON file

---

## 📌 Borrow system

- When a book is borrowed:
  - It becomes unavailable
  - Borrow date is stored
  - Due date is set to 7 days later

- When returned:
  - Book becomes available again
  - Removed from the user’s borrowed list

---

## 📊 Menu options

1. Add Book  
2. Add User  
3. Borrow Book  
4. Return Book  
5. View Books  
6. View Users  
7. Remove User  
8. Search User  
9. Search Book  
10. Save & Exit  

---

## 🚀 Future improvements

- Add login system
- Add fine for late returns
- Use a database instead of JSON
- Build a GUI version
- Improve search (partial matching)

---

## 👨‍💻 Author

Made by **Yuwal Rai**  
Just a beginner learning Python and building small projects step by step.
