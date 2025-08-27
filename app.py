from utils import database

USER_CHOICE = """Enter:
- 'a' to add new book
- 'l' to list all books
- 'r' to mark a book as read
- 'd' to delete a book
- 'q' to quit

Your choice: """


def menu():
    database.create_book_table()
    user_input = input(USER_CHOICE)
    if user_input == "q":
        print("YOU QUIT !!!")
    while user_input != "q":
        if user_input == "a":
            add_book()
        elif user_input == "l":
            list_book()
        elif user_input == "r":
            mark_as_read()
        elif user_input == "d":
            delete_book()
        else:
            print("Wrong input. Please Try Again")

        user_input = input(USER_CHOICE)


def add_book():
    name = input('Enter Book Name: ')
    author = input('Enter Author Name: ')

    database.add_book(name, author)


def list_book():
    books = database.list_book()
    for book in books:
        read = 'YES' if book['read'] else 'NO'
        print(f"{book['name']} by {book['author']}, read: {read}")


def mark_as_read():
    name = input("Enter the name of the book you just finished reading: ")

    database.mark_book_as_read(name)


def delete_book():
    name = input("Enter the name of the book you want to delete: ")

    database.del_book(name)


menu()
