import time
from . import constant

def check_balance():
    """Check balance for the current logged-in user"""
    # First check if user is logged in
    if not constant.current_account_id:
        print(" Please login first!")
        return

    constant.attempt = 0

    while constant.attempt < 3:
        user_pin = input("Enter your 4-digit pin to continue: ")

        if constant.verify_current_pin(user_pin):
            print("PIN VERIFICATION SUCCESSFUL!!!")
            print("Processing....")
            time.sleep(3)

            # Get balance from database
            balance = constant.get_current_balance()
            print(f"Your balance is ₦{balance}")
            break
        else:
            constant.attempt += 1
            remaining_attempts = 3 - constant.attempt
            if remaining_attempts > 0:
                print(f"You have entered an invalid pin, You have {remaining_attempts} attempt(s) remaining.")
            else:
                print("You Account has been temporary locked, Kindly visit the nearest SAM bank.")
                break


def social():
    print("Follow me on my socials. Select an option below:\n")
    print("A. Sam Instagram\nB. Sam Facebook")

