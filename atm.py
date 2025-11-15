import time
import random
accounts = {}
def create_account():
    print("\n----- Create New Account -----")
    name = input("Enter your name: ")
    acc_num = str(random.randint(10**9, 10**10 - 1))

    pin = input("Set your 4-digit PIN: ")
    balance = int(input("Enter initial deposit: ₹"))

    accounts[acc_num] = {
        "name": name,
        "pin": pin,
        "balance": balance,
        "history": []
    }

    print("\nAccount created successfully!")
    print(f"Your Account Number is: {acc_num}")
    print("Please remember it for login.\n")

def verify_pin(account):
    for attempt in range(3):
        pin = input("Enter PIN: ")
        if pin == accounts[account]["pin"]:
            print("PIN verified successfully.\n")
            return True
        print("Incorrect PIN.")
    print("Too many attempts! Card blocked.\n")
    return False



def withdraw(account):
    amount = int(input("Enter amount to withdraw: ₹"))
    if amount <= accounts[account]["balance"]:
        accounts[account]["balance"] -= amount
        accounts[account]["history"].append(f"Withdrawn ₹{amount}")
        print(f"₹{amount} withdrawn successfully.")
    else:
        print("Insufficient balance!")


def deposit(account):
    amount = int(input("Enter amount to deposit: ₹"))
    accounts[account]["balance"] += amount
    accounts[account]["history"].append(f"Deposited ₹{amount}")
    print(f"₹{amount} deposited successfully.")


def check_balance(account):
    print(f"Your balance: ₹{accounts[account]['balance']}")


def change_pin(account):
    old_pin = input("Enter current PIN: ")
    if old_pin == accounts[account]["pin"]:
        new_pin = input("Enter new PIN: ")
        accounts[account]["pin"] = new_pin
        print("PIN updated successfully.")
    else:
        print("Incorrect PIN!")


def show_history(account):
    print("\n----- Transaction History -----")
    if accounts[account]["history"]:
        for entry in accounts[account]["history"]:
            print(" -", entry)
    else:
        print("No transactions yet.")



print("===== Welcome to Canara Bank ATM =====")

while True:
    print("\n1. Insert Card")
    print("2. Create New Account")
    print("3. Exit ATM")

    main_choice = input("Enter choice: ")

    if main_choice == "2":
        create_account()
        continue
    elif main_choice == "3":
        print("Thank you for using Canara Bank ATM.")
        break

    if main_choice != "1":
        print("Invalid choice.")
        continue

    account_number = input("\nEnter your account number: ")

    if account_number not in accounts:
        print("Account not found! Try again or create new account.")
        continue

    print("Reading card...")
    time.sleep(1)

    if not verify_pin(account_number):
        continue


    while True:
        print("\n----- Transaction Menu -----")
        print("1. Cash Withdrawal")
        print("2. Cash Deposit")
        print("3. Check Balance")
        print("4. Change PIN")
        print("5. Transaction History")
        print("6. Remove Card (Exit)")

        choice = input("Enter your choice: ")

        if choice == '1':
            withdraw(account_number)
        elif choice == '2':
            deposit(account_number)
        elif choice == '3':
            check_balance(account_number)
        elif choice == '4':
            change_pin(account_number)
        elif choice == '5':
            show_history(account_number)
        elif choice == '6':
            print("Card removed. Thank you!\n")
            break
        else:
            print("Invalid choice.")
