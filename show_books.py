from Utils import Books

def Show_Books():
    if len(Books)==0:
        print("No books available in the library.")
    else:
        print("Books available in the library:")
        for book in Books:
            print(book)
            