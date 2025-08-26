import logging as lg
from database import user_table
from database import books_table
from database import history_table
# function barrowBook
def barrowBook(user_name):
    lg.info("User in Barrow Book page")
    book_title=input("Enter the title of the book you want : ")
    found=False
    for book_id,book in books_table.items():
        if book["title"]==book_title:
            found=True
            total_copies=book["copies"]
            if book["copies"]>0:
                # reduced copies -1
                book["copies"]=book["copies"]-1
                
                # add book to user hisory_table 
                history_table[user_name]["Borrowed"].append(f"{book_title}")
                lg.info(f"borrowed {book_title} book successfully")
                print(f"borrowed {book_title} book successfully")
            else:
                lg.warning("Sorry, this Book is out of stock")
                print("Sorry,this Book is out of stock")
    if not found:
            lg.warning("Book is not available")
            print("Book is not available")

            