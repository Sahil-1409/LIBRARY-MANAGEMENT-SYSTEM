from Utils import Books, Issued_Books,date_of_issue
from datetime import date


def Issue_Books():
    book_name=input("\nEnter the name of the book you want to issue: ").upper()
    if book_name in Books:
        Books.remove(book_name)
        Issued_Books.append(book_name)
        d=int(input("enter today's date:"))
        m=int(input("enter month:"))
        y=int(input("enter  the year:"))
        d1=date(y,m,d)
        date_of_issue.update({book_name:d1})
        

        print("\n\n\n\n👽RETURN POLICY👽\n\n\n\n")
        print("THE BOOK SHOULD BE RETURNED WITHIN 7 DAYS OTHERWISE FINE OF RUPPEE💲 10 PER DAY WILL BE IMPOSED\n\n")
        print(f'\nBook {book_name} successfully issued on date:',d1)
    else:
        print(f'\nBook {book_name} is not available in the  library.')
        Issue_Books()