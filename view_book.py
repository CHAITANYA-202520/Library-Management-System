import logging as lg
from database import user_table,books_table 
# function viewBook
def viewBook(user_name):
    lg.info("User in viewBook page")
    if user_name in user_table:
        if len(books_table)>0:
            lg.info(f"Users view  books are available in Library ")
            print(f"Users view  books are available in Library ")
            for book_id in books_table:
                print(f"{books_table[book_id]}")
        else:
            lg.warning("Books are not available in library")
            print("Books are not available in library")
    else:
        lg.warning("User not found")
        print("User not found")