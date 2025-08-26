import logging as lg
from database import history_table
# function viewBookHistory 
def viewBookHistory(user_name):
    lg.info("User in view book history page")
    if  user_name not in history_table:
        lg.warning("User not found")
        print("User not found")
    borrowed_books=history_table[user_name]["Borrowed"]
    returned_books=history_table[user_name]["Returned"]
    
    if not borrowed_books and not returned_books:
        lg.warning("No history available")
        print("No history available")
        return 
    # show borrowed_books for the user
    if borrowed_books:
        lg.info(f"Borrowed:{borrowed_books}")
        print(f"Borrowed:{borrowed_books}")
    # show returned_books for the user
    if returned_books:
        lg.info(f"Returned:{returned_books}")
        print(f"Returned:{returned_books}")
        

    