
from . import banking
from . import balance
from . import transfer
from . import data
from . import constant
from . import database_helper

def login():
    """Login with account number"""
    print("\nLOGIN TO YOUR ACCOUNT")
    print("-" * 30)

    while True:
        account_number = input("Enter your 10-digit account number: ").strip()

        if not account_number.isdigit() or len(account_number) != 10:
            print(" Invalid account number! Must be 10 digits.")
            continue

        # Check if account exists and login
        if constant.login_user(account_number):
            account = database_helper.get_account_by_number(account_number)
            print("Login successful!")            
            print(f" Welcome, {account[4]} {account[6]}!")  # first_name + last_name
            print(f" Current Balance: ₦{account[11]}")  # balance
            return True
        else:
            print(" Account not found! Please check your account number.")
            retry = input("Try again? (y/n): ").lower()
            if retry != 'y':
                return False

def main():
    print("\n==== Welcome to SAM Chatbanking =====")
    print("="*30)
    print(" Powered by MySQL Database ")
    print("="*30)

    # Ask user to login or create account
    while True:
        print("\n" + "="*40)
        print("What would you like to do?")
        print("1. Login to existing account")
        print("2. Create new account")
        print("3. Exit")
        print("="*40)

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            if login():
                break  # Successfully logged in, proceed to main menu
            # If login failed, loop continues

        elif choice == "2":
            print("\n ACCOUNT CREATION")
            banking.account_opening()
            continue  # After creating account, go back to login menu

        elif choice == "3":
            print(" Goodbye!")
            return

        else:
            print(" Invalid choice! Please enter 1, 2, or 3.")

    # Main banking menu (only accessible after login)
    while True:
        print("\n" + "="*40)
        print("HEllO,\nHow may I assist you today?")
        print("="*40)

        print("""
                A. Check Balance
                B. Account Opening (Create another account)
                C. Airtime Topup
                D. Send Money
                E. Buy Data
                F. Find SAM on FB and IG
                G. Logout
        """)
        choice = input("Enter your choice (A-G): ").upper()

        if choice == "A":
            balance.check_balance()
        elif choice == "B":
            banking.account_opening()
        elif choice == "C":
            banking.airtime()
        elif choice == "D":
            transfer.send_money()
        elif choice == "E":
            data.user()
        elif choice == "F":
            balance.social()
        elif choice == "G":
            print(" Logged out successfully!")
            # Reset session
            constant.current_account_id = None
            constant.current_balance = None
            constant.current_pin = None
            # Go back to login menu
            main()
            return
        else:
            print(" Invalid choice! Please enter A-G.")

        replay = input("\nDid you wish to perform another operation? (y/n): ").lower()
        if replay != "y":
            print(" Thank you for banking with SAM!")
            break

if __name__ == "__main__":
    main()
