accounts = []

def create_account():

    print("Select Account Type:")
    print("1. Saving Account")
    print("2. Current Account")

    choice = input("Enter choice (1/2): ")

    if choice == "1":
        acc_type = "saving"
    elif choice == "2":
        acc_type = "current"
        print("Its still under process")
        return
    else:
        print("Invalid selection!\n")
        return

    import random
    acc_no = random.randint(1,1000)
    acc_no_5digit = str(acc_no).zfill(5)
    print("Generated account number:", acc_no_5digit)

    # FIXED duplicate check
    for acc in accounts:
        if acc["acc_no"] == acc_no_5digit:
            print("Account number already exists!\n")
            return

    name = input("Enter name: ")

    balance = input("Enter initial deposit: ")
    if not balance.isdigit():
        print("Invalid amount!\n")
        return
    balance = float(balance)

    if balance < 500:
        print("Minimum balance ₹500 required!\n")
        return

    account = {
        "acc_no": acc_no_5digit,   
        "name": name,
        "balance": balance,
        "type": acc_type
    }

    accounts.append(account)
    print("Account Created Successfully!\n")


def deposit():
    acc_no = input("Enter account number: ").zfill(5)   
    amount = input("Enter amount to deposit: ")

    if not amount.isdigit():
        print("Invalid amount!\n")
        return
    amount = float(amount)

    for acc in accounts:
        if acc["acc_no"] == acc_no:
            acc["balance"] += amount
            print("Deposit Successful!\n")
            return

    print("Account not found!\n")


def withdraw():
    acc_no = input("Enter account number: ").zfill(5)
    amount = input("Enter amount to withdraw: ")

    if not amount.isdigit():
        print("Invalid amount!\n")
        return
    amount = float(amount)

    for acc in accounts:
        if acc["acc_no"] == acc_no:
            if acc["balance"] - amount < 500:
                print("Minimum balance of ₹500 must be maintained!\n")
            else:
                acc["balance"] -= amount
                print("Withdrawal Successful!\n")
            return

    print("Account not found!\n")


def check_balance():
    acc_no = input("Enter account number: ").zfill(5)   

    for acc in accounts:
        if acc["acc_no"] == acc_no:
            print(f"Account Holder: {acc['name']}")
            print(f"Account Type : {acc['type']}")
            print(f"Balance: ₹{acc['balance']}\n")
            return

    print("Account not found!\n")


def display_all():
    if not accounts:
        print("No accounts found!\n")
        return

    print("\n--- All Accounts ---")
    for acc in accounts:
        print(f"Acc No : {acc['acc_no']}")
        print(f"Name   : {acc['name']}")
        print(f"Type   : {acc['type']}")
        print(f"Balance: ₹{acc['balance']}")
        print("----------------------")
    print()


def calculate_interest():
    acc_no = input("Enter account number: ").zfill(5)   

    for acc in accounts:
        if acc["acc_no"] == acc_no:
            if acc["type"] == "saving":
                interest = acc["balance"] * 7.25 / 100
                print(f"Interest for 1 year: ₹{interest}\n")
            else:
                print("Interest not applicable for current account\n")
            return

    print("Account not found!\n")


def menu():
    while True:
        print("\n--- Bank Management System ---")
        print("1. Create account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check Balance")
        print("5. Display All accounts")
        print("6. Calculate Interest")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            create_account()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            check_balance()
        elif choice == "5":
            display_all()
        elif choice == "6":
            calculate_interest()
        elif choice == "7":
            print("Thank you for using bank system")
            break
        else:
            print("Invalid choice!\n")


menu()
