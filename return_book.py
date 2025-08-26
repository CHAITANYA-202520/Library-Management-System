import logging as lg
from database import history_table,books_table
# function returnBook
def returnBook(user_name):
    lg.info("User in Return book page")
    title_book=input("Enter the title of the book to be returned:")
    if title_book in history_table[user_name]["Borrowed"]:
        history_table[user_name]["Returned"].append(title_book)
        history_table[user_name]["Borrowed"].remove(title_book)
        for book_id,book_info in books_table.items():
            if book_info["title"]==title_book:
                book_info["copies"]+=1
                break
        lg.info(f"{title_book} Book returned successfully")
        print(f"{title_book} Book returned successfully")
    else:
        lg.warning(f"You didn't borrow  {title_book} book")
        print(f"You didn't borrow  {title_book} book")    

    