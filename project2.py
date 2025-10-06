import random

def print_user_details(acc_no):
    print("ACCOUNT DETAILS")
    print("Name :", users[acc_no]["name"])
    print("Acc No :", acc_no)
    print("PIN :", users[acc_no]["pin"])
    print("Balance : INR", users[acc_no]["balance"]) 

users = {98765: {"name": "charu", "pin": 2003, "balance": 5000}}



print("BANK MANAGEMENT SYSTEM")

def homepage():
    print("Press 1 for existing user")
    print("Press 2 for new user")

    choice = int(input("Enter a number: "))
    if choice == 1:
        existing_user()
    elif choice == 2:
        new_user()
    else:
        print("Please select option 1 or 2")
        homepage()  # Call again to retry

def existing_user():
    name = input("Enter your name: ")
    acc_no = int(input("Enter your account number: "))
    pin = int(input("Enter your 4 digit PIN: "))
    
    if acc_no in users and users[acc_no]["pin"] == pin: #does this account exist, and is the PIN correct?
        print("Welcome back", users[acc_no]["name"])
        print_user_details(acc_no)
        main_page(acc_no)
    
    else:
        print("Invalid account number or PIN!")
        homepage()

def new_user():
    name = input("Enter your name: ")
    acc_no = random.randint(10000, 20000)
    print("Your new account number is, Please remember this:", acc_no)
    pin = int(input("Enter the PIN you want to set: "))
    balance=0
    print("Account created successfully!")
   
    users[acc_no] = {
        "name": name,
        "pin": pin,
        "balance": balance}
    print_user_details(acc_no)
    
    
    main_page(acc_no)



def main_page(acc_no):
    print("press 1 for credit")
    print("press 2 for debit")
    print("press 3 to check balance")
    print("press 4 to delete account")
    print("press 5 to return to home page")

    choice_again=int(input("Please enter a no"))
    if choice_again==1:
        credit=int(input("enter the amount"))
        users[acc_no]["balance"]+=credit
        print("amount credited successfully!")
        print_user_details(acc_no)
        main_page(acc_no)
    elif choice_again==2:
        debit=int(input("enter the amount"))
        if debit>users[acc_no]["balance"]:
            print("insufficient balance")
            print_user_details(acc_no)
        else:
            users[acc_no]["balance"]-=debit
            print("amount debited successfully!")
            print_user_details(acc_no)
            main_page(acc_no)
    elif choice_again==3:
        print("your account balance is INR", users[acc_no]["balance"])
        print_user_details(acc_no)
        main_page(acc_no)
    elif choice_again==4:
        confirm=input("are you sure you want to delete?, type 'yes' or 'no:")
        if confirm=="yes":
            users.pop(acc_no)
            print("account deleted successfully")
        else:
            print("you entered no , couldn't delete")
            main_page(acc_no)
            
    elif choice_again==5:
        homepage()
    else:
        print( "invalid input , please select no from 1 -5 ")
        
homepage()