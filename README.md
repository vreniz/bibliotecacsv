# 📚 Library Management System

## 📌 Description
This is a command-line application developed in Python to manage a library system.  
It allows librarians to register books, manage loans, and control availability using CSV file storage.

---

## 🚀 Features

- ✅ Add new books (unique ID)
- ✅ List all books
- ✅ Search books by:
  - ID
  - Title
  - Author
- ✅ Borrow books (status → `borrowed`)
- ✅ Return books (status → `available`)
- ✅ Delete books (only if available)
- ✅ List only available books (extra feature)

---

## 🧱 Data Model

Each book contains the following fields:

- `id`: Unique identifier
- `title`: Book title
- `author`: Author name
- `genre`: Book category
- `status`: `available` or `borrowed`

---

## 💾 Data Persistence

All data is stored in a CSV file:


data/books.csv


The system uses:
- `csv.DictReader`
- `csv.DictWriter`

---

## 🛠 Technologies Used

- Python 🐍
- CSV file handling
- Lists and dictionaries
- Functions and modular design
- Input validation
- Exception handling (`try/except`)

---

## ▶️ How to Run

```bash
python main.py
```
---

## 📋 Menu

1. Add Book  
2. List Books  
3. Search Book  
4. Borrow Book  
5. Return Book  
6. Delete Book  
7. Show Available Books  
8. Exit  

---

## 🧠 Input Validation

All user inputs are validated using reusable functions in the main module:

- `read_positive_int()` → ensures valid positive integers (IDs)  
- `read_text()` → ensures:
  - non-empty input  
  - not only numbers  
  - no invalid characters  

This guarantees:

- Data integrity  
- Better user experience  
- Prevention of invalid records  

---

## 📌 Extra Feature

Displays only books with status:

- `available`  

---

## 🧠 Design Principles

- Separation of concerns (main vs CRUD)  
- Reusable validation functions  
- Clean and readable code  
- User-friendly interaction  
- Consistent naming conventions (English)  

---

## 📈 Future Improvements

- Add loan dates and return deadlines  
- Prevent duplicate books (title + author)  
- Add user authentication  
- GUI interface  
- Database integration (SQLite/MySQL)  

---

## 👩‍💻 Author

Developed as part of a programming assignment to practice:

- CRUD operations  
- File persistence (CSV)  
- Input validation  
- Clean code principles  