
#--------------------------SQLite-------------------------

import sqlite3
conn = sqlite3.connect("library.db")
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS books(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        author TEXT,
        year INTEGER,
        status BOOLEAN
    )          
""")
conn.commit()

#---------------------------menu---------------------------- 

def menu():
    print("************ Library Management ****************")
    print("1_Add book")
    print("2_Delete book")
    print("3_Lend book")
    print("4_Return book")
    print("5_Search")
    print("6_Show all")
    print("7_exit")


#----------------------add book---------------------------

def add():
    title = input("Title: ")
    author = input("Author: ")
    while True:
        try:
            year = int(input("Publicaton year: "))
            break
        except ValueError:
            print("Enter a number")
    
    while True:
        status = input("Status(borrow/free): ").strip()
        if status == "borrow":
            status = True
            break
        elif status == "free":
            status = False
            break
        else:
            print("Enter status(borrow/free): ")

    cursor.execute(
        "INSERT INTO books(title, author, year, status) VALUES (? , ?, ?, ?)",
        (title, author, year, status)
    )        
    conn.commit()


#--------------------delete book----------------------------

def delete():
    id = int(input("Enter book's ID: "))
    cursor.execute(
        "DELETE FROM books WHERE id = ?",
        (id,)
    )
    if cursor.rowcount > 0:
        print("The book removal was successful (: ")
    else:
        print("The book removal was not successful ): ")  
    conn.commit()
    

#--------------------lending--------------------------------

def lend():
    id = int(input("Enter book's id: "))
    cursor.execute(
        "SELECT * FROM books WHERE id = ?",
        (id,)
    )
    book = cursor.fetchone()
    if book is None:
        print("This book dowsn't exist. ")

    elif not book["status"]:
        cursor.execute(
            "UPDATE books SET status = ? WHERE id = ?",
            (True, id)
        )
        conn.commit()
        print("Borrowing book was successful (: ")
    
    else:
        print("Book on loan. ")


#------------------------returning---------------------------

def returning():
    while True:
        try:
            book_id = int(input("Enter book's ID: "))
            break
        except ValueError:
            print("Enter a valid number")

    cursor.execute(
        "SELECT * FROM books WHERE id = ?",
        (book_id,)
    )
    book = cursor.fetchone()
    if book is None:
        print("This book doesn't exist. ")

    elif book["status"]:
        cursor.execute(
            "UPDATE books SET status = ? WHERE id = ?",
            (False, book_id)
        )
        conn.commit()
        print("Returning book was successful (: ")
    
    else:
        print("Book is free. ")

#-------------------------search book-----------------------------

def search():
    print("1_Search by title")
    print("2_Search by author")
    print("3_Search by publish year")
    choice = input("Enter your choice: ")

    if choice == "1":
        title = input("Book's title: ")
        cursor.execute(
            "SELECT * FROM books WHERE title = ?",
            (title,)
        )
        book = cursor.fetchall()

        if book is None:
            print("This book doesn't exist ): ")

        else:
            print(f"Title: {book['title']}")
            print(f"Author: {book['author']}")
            print(f"Year: {book['year']}")

            if book["status"]:
                print("Status: borrow")
            else:
                print("Status: free")
        
    elif choice == "2":
        author = input("Book's author: ")
        cursor.execute(
            "SELECT * FROM books WHERE author = ?",
            (author,)
        )    
        book = cursor.fetchall()

        if book is None:
            print("This book doesn't exist ): ")
        else:
            print(f"Title: {book['title']}")
            print(f"Author: {book['author']}")
            print(f"Year: {book['year']}")

            if book["status"]:
                print("Status: borrow")
            else:
                print("Status: free")

    elif choice == "3":
        year = int(input("Book's publish year: "))
        cursor.execute(
            "SELECT * FROM books WHERE year = ?",
            (year,)
        )    
        book = cursor.fetchall()

        if book is None:
            print("This book doesn't exist ): ")
        else:
            print(f"Title: {book['title']}")
            print(f"Author: {book['author']}")
            print(f"Year: {book['year']}")

            if book["status"]:
                print("Status: borrow")
            else:
                print("Status: free")


#-------------------------show all---------------------------

def showAll():
    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()

    if not books:
        print("No books found.")
        return

    for book in books:
        print(f"ID: {book['id']}")
        print(f"Title: {book['title']}")
        print(f"Author: {book['author']}")
        print(f"Year: {book['year']}")
        
        if book['status']:
            print("status: borrow")
        else:
            print("status: free")
        print("-" * 20)


#----------------------------main------------------------------


while True:
    menu()
    choice = input("Enter your choice: ")
    if choice == "1":
        add()
    elif choice == "2":
        delete()
    elif choice == "3":
        lend()
    elif choice == "4":
        returning()
    elif choice == "5":
        search()
    elif choice == "6":
        showAll()
    elif choice == "7":
        conn.close()
        break
    else:
        print("Invalid")
        