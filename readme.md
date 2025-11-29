# Library Inventory Manager

A simple command-line based Library Inventory Management System built in Python.  
This project was created as part of the **Programming for Problem Solving using Python** course assignment.

## 📌 Features

- Add new books to the library
- Issue books (mark as "issued")
- Return books (mark as "available")
- Search books by title
- View all books
- Data is saved permanently using a JSON file
- Clean object-oriented structure using classes

---

## 📁 Project Structure

library-inventory-manager-krishna/
│
├── library_manager/
│ ├── init.py
│ ├── book.py
│ └── inventory.py
│
├── cli/
│ └── main.py
│
├── books.json
├── README.md
├── requirements.txt
└── .gitignore

yaml
Copy code

---

## 🧠 How It Works (Simple Explanation)

### **Book Class**
- Stores details like title, author, isbn, and status.
- Allows issuing and returning books.
- Converts book data into a dictionary for JSON saving.

### **Library Inventory**
- Manages a list of all books.
- Lets you add, search, issue, return, and display books.
- Handles saving and loading data from `books.json`.

### **CLI (main.py)**
- Provides an easy text-based menu for the user.
- Calls inventory methods based on user input.

---

## ▶️ How to Run the Program

1. Open Terminal / Command Prompt.
2. Navigate to the project folder:
cd "C:\Users\Krishna Mahajan\OneDrive\Desktop\library_project"

css
Copy code
3. Run the main program:
python main.py

css
Copy code

You will see a menu like this:

--- Library Menu ---

Add Book

Issue Book (by ISBN)

Return Book (by ISBN)

Search by Title

View All Books

Exit

yaml
Copy code

Choose any option by typing its number.

---

## 💾 Data Storage

All book data is automatically saved in:

books.json

yaml
Copy code

This lets the library remember all books even after closing the program.

---

## ✔️ Requirements

Python 3.8 or above  
Libraries used:
- json (built-in)
- pathlib (built-in)

---

## 👨‍💻 Created By
Krishna Mahajan  
(For course assignment submission)
