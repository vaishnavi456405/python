import json

library = []

# Add Book
def add_book():
    try:
        book_id = int(input("Enter Book ID: "))
        name = input("Enter Book Name: ")
        author = input("Enter Author Name: ")

        book = {
            "id": book_id,
            "name": name,
            "author": author,
            "issued": False
        }

        library.append(book)

        print("Book Added Successfully")

    except ValueError:
        print("Invalid Input")


# View Books
def view_books():

    if len(library) == 0:
        print("No Books Available")

    else:
        print("\nLibrary Books")

        for book in library:
            print(book)


# Search Book
def search_book():

    name = input("Enter Book Name to Search: ")

    found = False

    for book in library:

        if book["name"].lower() == name.lower():
            print(book)
            found = True

    if not found:
        print("Book Not Found")


# Issue Book
def issue_book():

    book_id = int(input("Enter Book ID to Issue: "))

    for book in library:

        if book["id"] == book_id:

            if book["issued"] == False:
                book["issued"] = True
                print("Book Issued Successfully")

            else:
                print("Book Already Issued")

            return

    print("Book Not Found")


# Return Book
def return_book():

    book_id = int(input("Enter Book ID to Return: "))

    for book in library:

        if book["id"] == book_id:

            if book["issued"] == True:
                book["issued"] = False
                print("Book Returned Successfully")

            else:
                print("Book was not issued")

            return

    print("Book Not Found")


# Delete Book
def delete_book():

    book_id = int(input("Enter Book ID to Delete: "))

    for book in library:

        if book["id"] == book_id:
            library.remove(book)
            print("Book Deleted Successfully")
            return

    print("Book Not Found")


# Save Data
def save_data():

    with open("library.txt", "w") as file:
        json.dump(library, file)

    print("Data Saved Successfully")


# Load Data
def load_data():

    global library

    try:
        with open("library.txt", "r") as file:
            library = json.load(file)

    except FileNotFoundError:
        library = []


# Main Program
load_data()

while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Delete Book")
    print("7. Save Data")
    print("8. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        view_books()

    elif choice == "3":
        search_book()

    elif choice == "4":
        issue_book()

    elif choice == "5":
        return_book()

    elif choice == "6":
        delete_book()

    elif choice == "7":
        save_data()

    elif choice == "8":
        save_data()
        print("Thank You")
        break

    else:
        print("Invalid Choice")