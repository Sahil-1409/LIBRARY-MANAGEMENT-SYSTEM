from Utils import Books, Issued_Books,date_of_issue
from datetime import date

def Return_Books(): 
    book_name=input('\nEnter the name of the book you want to return: ').upper()
    if book_name in Issued_Books:
        Issued_Books.remove(book_name)
        Books.append(book_name)
        
    else:
        print(f'\nBook {book_name} was not issued from the library.')
        Return_Books()
    d=int(input("enter today's date:"))
    m=int(input("enter month:"))
    y=int(input("enter  the year:"))
    d2=date(y,m,d)

    print("date of return is:",d2)
    diff=d2-date_of_issue[book_name]
    days=diff.days
    fine=0
    if (days)>7:
        fine=((days)-7)*10

        print("YOU RETURNED THE BOOK LATE SO YOU HAVE TO PAY THE FINE OF:",fine)
        print(f'\nBook {book_name} returned successfully!')
    else:
        print("you returned the book on time")

    