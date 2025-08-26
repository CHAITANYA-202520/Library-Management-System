# import modules
import logging as lg
from database import user_table,books_table
from view_book import viewBook
from barrow_book import barrowBook
from view_book_history import viewBookHistory
from return_book import returnBook
from exit import exit_fun

# setup logging
lg.basicConfig(
    filename="app.log",
    level=lg.DEBUG,
    format="[%(asctime)s-%(levelname)s]-%(message)s"
)

#operations
operations=(
    "1.View Book \n",
    "2.Borrow Book \n",
    "3.Return Book \n",
    "4.View Book History \n",
    "5.Exit \n"
)

#checking valid user
def valid_user(user_name:int, password:int):
    lg.debug("User in login page")
    if user_id in user_table:
        if user_table[user_name]==password:
            lg.info("User successfully logged in")
            print("User successfully logged in")
            return True
        else:
            lg.warning("Please check yout login credentials")
            print("Please check yout login credentials")
            return False
    else:
            lg.warning("Please check yout login credentials")
            print("Please check yout login credentials")
            return False
# chose_operation function
def chose_operation(user_name,choice):
    lg.info("Please select operation {operation[choice-1]}")
    val=False
    if choice==1:
        viewBook(user_name=user_id)
    elif choice==2:
        barrowBook(user_name=user_id)
    elif choice==3:
        returnBook(user_name=user_id)
    elif choice==4:
        viewBookHistory(user_name=user_id)
    elif choice==5:
        val=exit_fun()
    else:
        print("Please select operation in between 1-5")
    if val:
        return val

#main function
if __name__ =="__main__":
    print("Welcome to the Library Management System")
    lg.info("Welcome to the Library Management System")
    user_id=int(input("Please enter the user id:"))
    password=int(input("Please enter the password:"))
    while True:
        if valid_user(user_name=user_id,password=password):
            print(*operations)
            choice=int(input("Please select the operation in between 1-5:"))
            exit_fun_val=chose_operation(user_name=user_id,choice=choice)
            if exit_fun_val:
                 break
        else:
            print("User not found,Please check your login credentials")
            break

